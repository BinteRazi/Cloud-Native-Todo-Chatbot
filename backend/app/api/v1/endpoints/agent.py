import sys
import os
# Add the backend root directory to the path to allow imports
backend_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
sys.path.append(backend_root)

from typing import Dict, Any, List
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from pydantic import BaseModel
import uuid
from datetime import datetime, timedelta

from dependencies import get_current_user
from models import get_session
from app.models.conversation import Conversation, Message
from app.schemas.conversation import ConversationCreate, MessageCreate, ConversationRead
from app.lib.cohere_client import cohere_service

router = APIRouter(prefix="/agent", tags=["agent"])

# Define the available tools based on the constitution
TOOLS = [
    {
        "name": "create_task",
        "description": "Create a new task",
        "parameter_definitions": {
            "title": {
                "description": "Task title",
                "type": "str",
                "required": True
            },
            "description": {
                "description": "Task description",
                "type": "str",
                "required": False
            },
            "priority": {
                "description": "Task priority (High/Medium/Low)",
                "type": "str",
                "required": False
            },
            "tags": {
                "description": "Task tags as array of strings",
                "type": "str[]",
                "required": False
            },
            "due_date": {
                "description": "Due date in YYYY-MM-DD or YYYY-MM-DD HH:MM format",
                "type": "str",
                "required": False
            },
            "recurrence": {
                "description": "Recurrence pattern (daily/weekly/monthly/yearly)",
                "type": "str",
                "required": False
            }
        }
    },
    {
        "name": "list_tasks",
        "description": "List user's tasks with filters",
        "parameter_definitions": {
            "filter_status": {
                "description": "Filter by status (all/pending/completed)",
                "type": "str",
                "required": False
            },
            "filter_priority": {
                "description": "Filter by priority (High/Medium/Low)",
                "type": "str",
                "required": False
            },
            "filter_tag": {
                "description": "Filter by tag",
                "type": "str",
                "required": False
            },
            "search_keyword": {
                "description": "Search keyword",
                "type": "str",
                "required": False
            },
            "sort_by": {
                "description": "Sort by (priority/title/due_date/creation)",
                "type": "str",
                "required": False
            }
        }
    },
    {
        "name": "update_task",
        "description": "Update a task by ID",
        "parameter_definitions": {
            "task_id": {
                "description": "Task ID to update",
                "type": "int",
                "required": True
            },
            "title": {
                "description": "New task title",
                "type": "str",
                "required": False
            },
            "description": {
                "description": "New task description",
                "type": "str",
                "required": False
            },
            "priority": {
                "description": "New task priority (High/Medium/Low)",
                "type": "str",
                "required": False
            },
            "tags": {
                "description": "New task tags as array of strings",
                "type": "str[]",
                "required": False
            },
            "due_date": {
                "description": "New due date in YYYY-MM-DD or YYYY-MM-DD HH:MM format",
                "type": "str",
                "required": False
            },
            "recurrence": {
                "description": "New recurrence pattern (daily/weekly/monthly/yearly)",
                "type": "str",
                "required": False
            }
        }
    },
    {
        "name": "delete_task",
        "description": "Delete a task by ID",
        "parameter_definitions": {
            "task_id": {
                "description": "Task ID to delete",
                "type": "int",
                "required": True
            }
        }
    },
    {
        "name": "mark_complete",
        "description": "Toggle task completion; auto-reschedule recurring",
        "parameter_definitions": {
            "task_id": {
                "description": "Task ID to mark complete/incomplete",
                "type": "int",
                "required": True
            },
            "complete": {
                "description": "Whether to mark complete (true) or incomplete (false)",
                "type": "bool",
                "required": False
            }
        }
    },
    {
        "name": "get_upcoming_tasks",
        "description": "Get overdue and upcoming tasks",
        "parameter_definitions": {}
    },
    {
        "name": "get_user_info",
        "description": "Get logged-in user's basic info (e.g., email)",
        "parameter_definitions": {}
    }
]


class ChatRequest(BaseModel):
    message: str
    conversation_id: str = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    tool_calls: List[Dict[str, Any]]
    finish_reason: str


@router.post("/chat", response_model=ChatResponse)
async def chat_with_agent(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
    db_session=Depends(get_session)
):
    user_id = current_user.get("sub")
    """
    Chat with the AI agent that can manage tasks using natural language
    """
    try:
        # Get or create conversation
        conversation_id = request.conversation_id or str(uuid.uuid4())

        # Retrieve conversation history from database if it exists
        conversation = db_session.get(Conversation, conversation_id)

        # If conversation exists, verify it belongs to the current user
        if conversation:
            if conversation.user_id != user_id:
                raise HTTPException(status_code=403, detail="Access denied: Conversation does not belong to user")

            # Update the conversation's expiry date to 30 days from now for active conversations
            conversation.updated_at = datetime.utcnow()
            conversation.expires_at = datetime.utcnow() + timedelta(days=30)
            db_session.add(conversation)
        else:
            # Create new conversation for the user
            conversation_data = ConversationCreate(
                id=conversation_id,
                user_id=user_id
            )
            conversation = Conversation(**conversation_data.dict())
            conversation.expires_at = datetime.utcnow() + timedelta(days=30)  # Set expiry to 30 days from creation
            db_session.add(conversation)

        db_session.commit()

        # Get conversation messages
        messages = db_session.query(Message).filter(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at).all()

        # Format messages for Cohere
        chat_history = []
        for msg in messages:
            role = "USER" if msg.role == "user" else "CHATBOT"
            chat_history.append({
                "role": role,
                "message": msg.content
            })

        # Call Cohere with tools
        result = cohere_service.chat_with_tools(
            message=request.message,
            conversation_history=chat_history,
            tools=TOOLS,
            user_id=user_id
        )

        # Save user message to conversation
        user_message = MessageCreate(
            conversation_id=conversation_id,
            role="user",
            content=request.message
        )
        db_session.add(Message(**user_message.dict()))

        # Save AI response to conversation
        ai_message = MessageCreate(
            conversation_id=conversation_id,
            role="assistant",
            content=result["response"]
        )
        db_session.add(Message(**ai_message.dict()))
        db_session.commit()

        return ChatResponse(
            response=result["response"],
            conversation_id=conversation_id,
            tool_calls=result["tool_calls"],
            finish_reason=result["finish_reason"]
        )

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@router.get("/tools")
async def get_available_tools():
    """
    Get the list of available tools for the AI agent
    """
    return {"tools": TOOLS}


class ConversationSummary(BaseModel):
    id: str
    created_at: datetime
    updated_at: datetime
    last_message_preview: str


class ConversationsResponse(BaseModel):
    conversations: List[ConversationSummary]


@router.get("/conversations", response_model=ConversationsResponse)
async def get_recent_conversations(
    current_user: dict = Depends(get_current_user),
    db_session=Depends(get_session)
):
    user_id = current_user.get("sub")
    """
    Get user's recent conversations (within 30-day retention period)
    """
    try:
        # Get conversations for the user that haven't expired
        current_time = datetime.utcnow()
        conversations = db_session.query(Conversation).filter(
            Conversation.user_id == user_id,
            Conversation.expires_at > current_time  # Only non-expired conversations
        ).order_by(Conversation.updated_at.desc()).all()

        # Build summary for each conversation
        conversation_summaries = []
        for conv in conversations:
            # Get the most recent message for preview
            last_message = db_session.query(Message).filter(
                Message.conversation_id == conv.id
            ).order_by(Message.created_at.desc()).first()

            preview = last_message.content[:50] + "..." if last_message and len(last_message.content) > 50 else (
                last_message.content if last_message else "No messages yet"
            )

            conversation_summaries.append(ConversationSummary(
                id=conv.id,
                created_at=conv.created_at,
                updated_at=conv.updated_at,
                last_message_preview=preview
            ))

        return ConversationsResponse(conversations=conversation_summaries)

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving conversations: {str(e)}")


@router.delete("/conversations/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    current_user: dict = Depends(get_current_user),
    db_session=Depends(get_session)
):
    user_id = current_user.get("sub")
    """
    Delete a specific conversation and all its messages
    """
    try:
        # Verify the conversation belongs to the user
        conversation = db_session.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        ).first()

        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found or access denied")

        # Delete all messages in the conversation first (due to foreign key constraint)
        db_session.query(Message).filter(Message.conversation_id == conversation_id).delete()

        # Delete the conversation
        db_session.delete(conversation)
        db_session.commit()

        return {"message": "Conversation deleted successfully"}

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting conversation: {str(e)}")