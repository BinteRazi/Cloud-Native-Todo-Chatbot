# Cohere AI Agent Integration Guide

This document explains how to set up and use the AI agent functionality in the Todo application using Cohere's API.

## Setup Instructions

### 1. Environment Variables

Copy the example environment file and add your actual API keys:

```bash
cp .env.example .env
```

Then edit the `.env` file to add your actual API keys:

```env
COHERE_API_KEY=your_actual_cohere_api_key_here
NEON_DATABASE_URL=your_neon_database_url_here
BETTER_AUTH_SECRET=your_better_auth_secret_here
```

### 2. Install Dependencies

Make sure you have the Cohere Python client installed:

```bash
pip install cohere
```

### 3. Database Setup

The application will automatically create the necessary database tables on startup, including:
- `conversations` table to store chat conversation history
- `messages` table to store individual messages

## API Endpoints

### Chat with AI Agent
```
POST /api/{user_id}/agent/chat
```

**Request Body:**
```json
{
  "message": "Add a task to buy groceries",
  "conversation_id": "optional-conversation-id"
}
```

**Response:**
```json
{
  "response": "I've created a task 'buy groceries'",
  "conversation_id": "unique-conversation-id",
  "tool_calls": [...],
  "finish_reason": "COMPLETE"
}
```

### Get Available Tools
```
GET /api/{user_id}/agent/tools
```

Returns the list of available tools that the AI agent can use to interact with your tasks.

## Available Tools

The AI agent can use these tools to manage your tasks:

1. **create_task** - Create a new task with title, description, priority, tags, due date, and recurrence
2. **list_tasks** - List tasks with various filters (status, priority, tag, search, sort)
3. **update_task** - Update an existing task by ID
4. **delete_task** - Delete a task by ID
5. **mark_complete** - Toggle task completion status
6. **get_upcoming_tasks** - Get overdue and upcoming tasks
7. **get_user_info** - Get the logged-in user's basic information

## Security

- All agent endpoints require JWT authentication
- User isolation is enforced - users can only access their own conversations and tasks
- API keys are stored securely in environment variables
- Conversation history is tied to user accounts

## Usage Examples

Natural language commands that work with the AI agent:

- "Add a task to buy groceries"
- "List all my pending tasks"
- "Mark task #5 as complete"
- "Update the deadline for task #3 to tomorrow"
- "Show me high priority tasks due this week"

## Development

The AI agent integration is located in:
- `backend/app/lib/cohere_client.py` - Cohere client wrapper
- `backend/app/api/v1/endpoints/agent.py` - API endpoints
- `backend/app/models/conversation.py` - Database models for conversations
- `backend/app/schemas/conversation.py` - Pydantic schemas for conversations