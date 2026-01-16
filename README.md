# Evolution of Todo - AI-Powered Task Management

This is the evolution of a simple todo application, built as a full-stack web application with Next.js frontend and FastAPI backend, enhanced with AI agent capabilities using Cohere's API. The application follows the principles of Spec-Driven Development (SDD).

## 🚀 Features

- **AI-Powered Task Management**: Natural language interaction with your tasks using Cohere AI
- **Full Authentication**: Secure JWT-based authentication with Better Auth
- **Task Management**: Create, read, update, delete, and mark tasks as complete
- **Advanced Features**: Priorities, tags, due dates, recurring tasks
- **Smart Filtering**: Search, filter, and sort tasks
- **Conversation History**: Persistent chat history with the AI agent
- **Mobile Responsive**: Works on all device sizes

## 🛠️ Tech Stack

- **Frontend**: Next.js 16+, TypeScript, Tailwind CSS
- **Backend**: FastAPI, Python 3.11+, SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **AI Integration**: Cohere API for natural language processing
- **Architecture**: Monorepo structure with Spec-Driven Development

## 📁 Project Structure

```
├── backend/                 # FastAPI backend with AI agent integration
├── frontend/                # Next.js frontend application
├── docs/                    # Documentation for AI agent setup
├── specs/                   # Specifications and architecture docs
├── .specify/               # Spec-Kit configuration
├── .claude/                # Claude Code agent configurations
├── history/                # Prompt history records
└── .env.example           # Environment variables template
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Cohere API key
- Neon PostgreSQL database

### Setup Instructions

1. **Clone and Install Backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   pip install cohere
   ```

2. **Set Up Environment Variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your actual API keys
   ```

3. **Run Backend**
   ```bash
   python main.py
   ```

4. **Set Up Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

For detailed setup instructions, see [docs/quick-start-ai-agent.md](./docs/quick-start-ai-agent.md)

## 🤖 AI Agent Capabilities

The AI agent can understand and execute natural language commands such as:

- "Add a task to buy groceries with high priority"
- "List all my pending tasks due this week"
- "Mark task #5 as complete"
- "Show me tasks tagged as 'work'"
- "Update the deadline for 'Project Report' to Friday"

## 📊 API Endpoints

### AI Agent Endpoints
- `POST /api/{user_id}/agent/chat` - Chat with the AI agent
- `GET /api/{user_id}/agent/tools` - Get available tools

### Standard Task Endpoints
- `GET /api/{user_id}/tasks` - List tasks
- `POST /api/{user_id}/tasks` - Create task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

## 🛡️ Security

- JWT-based authentication for all API endpoints
- User isolation - users can only access their own data
- Secure API key storage using environment variables
- AI agent conversations tied to authenticated user sessions

## 📚 Documentation

- [AI Agent Setup Guide](./docs/ai-agent-setup.md)
- [Quick Start Guide](./docs/quick-start-ai-agent.md)

## 🏗️ Architecture

This project follows a strict monorepo structure with:
- Separation of concerns between frontend and backend
- Centralized specifications in the `specs/` directory
- Reusable intelligence through agent architecture
- Consistent coding standards and quality measures

## 🎯 Hackathon Phase 3 Goals

This implementation represents Phase 3 of the hackathon, featuring:
- AI-native system architecture
- Reusable intelligence components
- Natural language task management
- Conversational AI agent
- Advanced task management features

## 🤝 Contributing

Feel free to fork this repository and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.