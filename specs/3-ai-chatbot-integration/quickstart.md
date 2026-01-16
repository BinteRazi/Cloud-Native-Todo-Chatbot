# Quick Start: AI Chatbot Integration

## Prerequisites
- Node.js 18+ for frontend
- Python 3.11+ for backend
- Cohere API key
- Neon PostgreSQL database

## Setup Steps

### 1. Environment Configuration
```bash
# Add to your .env file
COHERE_API_KEY=your_cohere_api_key_here
NEON_DATABASE_URL=your_neon_db_url_here
BETTER_AUTH_SECRET=your_auth_secret_here
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install cohere

# Run the server (creates necessary tables including conversations)
python main.py
```

### 3. Frontend Integration
The WCAG 2.1 AA compliant floating chatbot UI will be automatically available on all authenticated pages. The component handles:
- JWT token attachment with automatic refresh during active sessions
- Real-time messaging interface with typing indicators
- Conversation history management with 30-day persistence
- Accessibility features for keyboard navigation and screen readers

### 4. API Usage
Interact with the AI agent using natural language:
- "Add a task to buy groceries with high priority"
- "Show me all pending tasks"
- "Mark task #5 as complete"
- "Update the due date for 'Project Report' to Friday"
- "What's my email?" (to get user info)

## Key Endpoints
- `POST /api/{user_id}/agent/chat` - Chat with the AI agent
- `GET /api/{user_id}/agent/tools` - Get available tools
- `GET /api/{user_id}/agent/conversations` - Get recent conversations (30-day retention)

## Verification
After setup, verify the integration works:
1. Log into the application
2. Click the floating chatbot icon
3. Send a natural language command like "Add a test task"
4. Verify the task appears in your task list
5. Check that conversation history persists across sessions for 30 days
6. Verify accessibility features work with keyboard navigation