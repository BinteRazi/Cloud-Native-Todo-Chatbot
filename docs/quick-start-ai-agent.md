# Quick Start: Todo App with AI Agent

## Prerequisites

- Python 3.11+
- Node.js 18+
- Cohere API key
- Neon PostgreSQL database

## Setup

### 1. Clone and Install Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

```bash
# Copy environment file
cp .env.example .env

# Edit .env and add your actual API keys
nano .env
```

Required environment variables:
- `COHERE_API_KEY` - Your Cohere API key
- `NEON_DATABASE_URL` - Your Neon PostgreSQL database URL
- `BETTER_AUTH_SECRET` - Secret for Better Auth

### 3. Install Cohere Client

```bash
pip install cohere
```

### 4. Run Backend

```bash
# Make sure you're in the backend directory
cd backend

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the server
python main.py
```

The backend will start on `http://localhost:8000`

### 5. Set Up Frontend

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.local.example .env.local

# Edit environment variables
nano .env.local
```

### 6. Run Frontend

```bash
# In frontend directory
npm run dev
```

The frontend will start on `http://localhost:3000`

## Using the AI Agent

Once both backend and frontend are running, you can interact with the AI agent:

1. Log in to the application
2. Navigate to the AI agent interface
3. Use natural language to manage your tasks:
   - "Add a task to buy groceries"
   - "Show me all pending tasks"
   - "Mark task #5 as complete"

## API Endpoints

The AI agent is accessible via the API at:
- `POST /api/{user_id}/agent/chat` - Chat with the AI agent
- `GET /api/{user_id}/agent/tools` - Get available tools

## Troubleshooting

### Common Issues

1. **API Key Issues**: Make sure COHERE_API_KEY is set correctly in your .env file
2. **Database Connection**: Verify your NEON_DATABASE_URL is correct
3. **Authentication**: Ensure JWT tokens are being passed correctly

### Checking Setup

Verify your backend is running:
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "Todo API",
  "version": "1.0.0",
  "database": "connected"
}
```