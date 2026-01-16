# AI Chatbot Setup Guide

This document provides instructions for setting up and using the AI-powered chatbot in the Todo application.

## Overview

The AI chatbot allows users to manage their tasks using natural language commands. The chatbot is integrated into the frontend as a floating component and communicates with backend services through the Cohere API.

## Prerequisites

- Node.js 18+ for frontend
- Python 3.11+ for backend
- Cohere API key
- Neon PostgreSQL database

## Configuration

### 1. Environment Variables

Add the following to your `.env` file:

```env
# Backend (FastAPI) environment variables
NEON_DATABASE_URL=your_neon_db_url_here
BETTER_AUTH_SECRET=your_auth_secret_here
BETTER_AUTH_URL=http://localhost:3000
COHERE_API_KEY=your_cohere_api_key_here

# Frontend (Next.js) environment variables
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies (includes Cohere)
pip install -r requirements.txt

# Run the server (creates necessary tables including conversations)
python main.py
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

## Usage

The floating chatbot will be available on all authenticated pages. Click the chat icon in the bottom-right corner to open the chat interface.

### Supported Commands

The AI chatbot can handle the following types of commands:

- **Task Creation**: "Add a task to buy groceries with high priority"
- **Task Listing**: "Show me all pending tasks" or "List tasks due this week"
- **Task Updates**: "Change the due date for task #5 to Friday" or "Update the priority of 'grocery shopping' to medium"
- **Task Deletion**: "Delete task #3" or "Remove the meeting task"
- **Task Completion**: "Mark task #7 as complete" or "Uncheck the report task"
- **Upcoming Tasks**: "What's overdue?" or "Show me upcoming tasks"
- **User Info**: "What's my email?"

### Conversation Features

- **Persistent History**: Conversations are saved for 30 days
- **Context Awareness**: The chatbot remembers conversation context across multiple exchanges
- **Smart Clarifications**: When commands are ambiguous, the chatbot will ask clarifying questions
- **Accessibility**: WCAG 2.1 AA compliant interface with keyboard navigation support

## Architecture

### Backend Components

- `backend/app/api/v1/endpoints/agent.py`: AI agent endpoints with tool integration
- `backend/app/lib/cohere_client.py`: Cohere API client with error handling
- `backend/app/models/conversation.py`: Conversation and message data models
- `backend/app/schemas/conversation.py`: Pydantic schemas for conversation data

### Frontend Components

- `frontend/components/ai-chatbot/FloatingChatbot.tsx`: Main floating chatbot component
- `frontend/components/ai-chatbot/ChatInterface.tsx`: Chat interface with message display
- `frontend/components/ai-chatbot/MessageBubble.tsx`: Individual message bubble component
- `frontend/components/ai-chatbot/TypingIndicator.tsx`: Visual indicator for AI processing
- `frontend/components/ai-chatbot/ChatHistory.tsx`: Conversation history panel
- `frontend/lib/api/ai-agent.ts`: API client with automatic JWT refresh

## Security Features

- **User Isolation**: Conversations are scoped to individual users
- **JWT Authentication**: All API calls require valid authentication tokens
- **Automatic Refresh**: JWT tokens are automatically refreshed during active sessions
- **Data Protection**: User data is isolated and protected

## Error Handling

- **Graceful Degradation**: When AI services are unavailable, the system falls back to manual task operations
- **User-Friendly Messages**: Error messages are designed to be helpful and clear
- **Fallback Options**: Users are notified when AI is unavailable and guided to alternative solutions

## Troubleshooting

### Common Issues

1. **Chatbot not appearing**: Ensure you're logged in and the AuthProvider is properly set up in the layout
2. **API errors**: Check that your Cohere API key is correctly configured in environment variables
3. **Authentication issues**: Verify JWT tokens are being properly attached to requests
4. **Database errors**: Ensure the conversation tables were created during backend startup

### Performance

- AI responses should be delivered within 3 seconds for 95% of requests
- Conversation history loads quickly with proper indexing
- The system handles concurrent chat sessions without performance degradation