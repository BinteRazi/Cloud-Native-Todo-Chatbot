<!-- SYNC IMPACT REPORT:
Version change: 1.2.0 → 1.3.0
Modified principles: I. Monorepo Structure (expanded to include containerization artifacts), II. Authentication & Security (expanded to cover Kubernetes secrets), III. Fixed API Contract (maintained for containerized services)
Added sections: IX. Containerization & AI Tools, X. Kubernetes Deployment Standards, XI. DevOps & Infrastructure as Code
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

# hackathon-todo Constitution
<!-- Phase IV - Local Kubernetes Deployment with AI-Assisted Infrastructure -->

## Core Principles

### I. Monorepo Structure
<!-- Enforces consistent project organization and simplifies dependency management -->
Frontend and backend code must be organized in a strict monorepo structure:
- frontend/ → Next.js 16+ App Router + TypeScript + Tailwind
- backend/ → FastAPI + SQLModel + Python 3.11+
- specs/ → All specifications (features, api, database, ui)
- .specify/ → Spec-Kit configuration and templates
- Dockerfile* → Containerization artifacts for each service
- helm/ → Kubernetes Helm charts and values
- k8s/ → Kubernetes manifests (when not using Helm)
<!-- This ensures unified version control, easier collaboration, and consistent deployment -->

### II. Authentication & Security (NON-NEGOTIABLE)
<!-- Critical for protecting user data and preventing unauthorized access -->
Authentication and security must follow these mandatory requirements:
- Use Better Auth (frontend) + JWT tokens
- Shared secret: BETTER_AUTH_SECRET (environment variable)
- Every single API endpoint MUST verify JWT token and extract user_id from token ('sub' claim)
- Compare extracted user_id with {user_id} in URL path
- Return 401 if no/invalid token, return 403 if user_id mismatch
- NEVER return or allow modification of another user's tasks
- AI Agent endpoints must also verify JWT and enforce same user isolation
- AI Agent must maintain conversation context only for authenticated user
- Kubernetes Secrets must be used to store sensitive data like API keys and database credentials
- Containerized applications must not expose secrets in environment variables or logs
<!-- This prevents cross-user data access and ensures proper authentication -->

### III. Fixed API Contract
<!-- Ensures consistent interface between frontend and backend -->
API endpoints must follow the fixed contract structure:
- Base: /api/{user_id}/
- GET    /api/{user_id}/tasks → list (query: ?status=all|pending|completed)
- POST   /api/{user_id}/tasks → create
- GET    /api/{user_id}/tasks/{id} → detail
- PUT    /api/{user_id}/tasks/{id} → update
- DELETE /api/{user_id}/tasks/{id} → delete
- PATCH  /api/{user_id}/tasks/{id}/complete → toggle completion
- POST   /api/{user_id}/agent/chat → AI agent conversation endpoint
<!-- This provides predictable interfaces and simplifies frontend/backend integration -->

### IV. Database Schema with Neon PostgreSQL
<!-- Defines the data persistence layer and relationships -->
Database tables must follow SQLModel specifications with Neon Serverless PostgreSQL:
- users (managed by Better Auth): id (str PK), email, name, created_at
- tasks: id (integer PK autoincrement), user_id (str FK → users.id indexed), title (str not null max 200), description (text nullable max 1000), completed (bool default false), created_at (datetime), updated_at (datetime)
- conversations: id (uuid PK), user_id (str FK → users.id), created_at (datetime), updated_at (datetime), messages (JSONB)
<!-- This ensures data integrity and proper relationship management -->

### V. Coding Style & Quality Standards
<!-- Maintains code consistency and quality across the team -->
Frontend and backend must follow these quality standards:
- Frontend: Server Components by default, Client components only when needed ('use client'), Tailwind CSS only, API calls → centralized /lib/api.ts with JWT auto-attach
- Backend: Use SQLModel for models & queries, Pydantic models for request/response bodies, Dependency injection for database session, Raise HTTPException for all errors
- AI Agent: Use Cohere API for generation and tool calling, maintain reasoning step-by-step, handle all app features via tools
<!-- This creates uniform code style and reduces cognitive load across the codebase -->

### VI. Development Workflow (MANDATORY)
<!-- Ensures systematic and consistent development process -->
Development must follow this exact sequence:
1. Read relevant spec file (@specs/...)
2. Plan the change (small steps)
3. Backend first (models → routes → middleware)
4. Frontend second (api client → components → pages)
5. Add basic error handling & loading states
6. Think about mobile responsiveness (Tailwind)
<!-- This systematic approach minimizes integration issues and ensures complete features -->

### VII. AI Agent Integration (MANDATORY)
<!-- Defines the AI chatbot functionality and integration requirements -->
AI Agent (TodoAgent) must follow these specifications:
- Role: Intelligent AI chatbot integrated into the full-stack web application to assist authenticated users in managing tasks via natural language conversations
- Core behavior: Helpful, concise, friendly, and professional; always reason step-by-step before responding or calling tools
- Tool usage: Use tools only when necessary to fulfill user requests; confirm ambiguous or destructive actions
- Feature coverage: Handle all app features including add, delete, update, mark complete/incomplete, list/view tasks, search/filter/sort, priorities (High/Medium/Low), tags, recurring tasks (daily/weekly/monthly/yearly), due dates, overdue/upcoming reminders
- Privacy: Never share or assume data across users; maintain user privacy in all operations
- Available tools: create_task, list_tasks, update_task, delete_task, mark_complete, get_upcoming_tasks, get_user_info
<!-- This enables natural language task management while maintaining security and functionality -->

### VIII. Natural Language Processing Standards
<!-- Ensures consistent and reliable AI interaction -->
Natural language processing must meet these standards:
- Use Cohere's API for generation and tool calling, adapted from OpenAI-style agent SDK patterns
- Implement step-by-step reasoning before taking actions
- Provide clear confirmation for destructive operations (deletes, updates)
- Handle error cases gracefully and suggest alternatives when tools fail
- Maintain conversation context and history appropriately
- Support complex natural language queries with multiple parameters
<!-- This ensures reliable and user-friendly AI interactions -->

### IX. Containerization & AI Tools (MANDATORY)
<!-- Defines containerization standards and AI-assisted development practices -->
Containerization and AI-assisted infrastructure development must follow these requirements:
- Use Gordon (docker ai) for Dockerfile generation, building, tagging, and pushing images
- Dockerfiles must be generated via AI tools, not written manually
- Each service (frontend, backend, AI agent) must have its own container image
- Image tags must follow semantic versioning (vX.Y.Z) or git commit hashes
- Use AI tools for docker-compose.yml generation when needed for local development
- All containerization artifacts must be reproducible and deterministic
<!-- This ensures consistent containerization practices and leverages AI for infrastructure -->

### X. Kubernetes Deployment Standards
<!-- Defines Kubernetes deployment requirements for local Minikube cluster -->
Kubernetes deployments must follow these mandatory requirements:
- Deploy to local Minikube cluster only (no cloud providers - AWS/GCP/Azure forbidden)
- Use Docker Desktop or Minikube's built-in Docker driver
- Create separate Deployments and Services for frontend and backend
- Use Kubernetes Secrets to inject Cohere API key and other sensitive data into pods
- Expose frontend service via LoadBalancer or NodePort for external access from Minikube
- Use Helm charts for deployment (manually written charts are forbidden - use AI tools to generate)
- Stateful deployments are forbidden - use stateless demos with emptyDir or in-memory storage
- Helm charts must be parameterized and reusable with configurable values
<!-- This ensures consistent Kubernetes deployment practices and local-first approach -->

### XI. DevOps & Infrastructure as Code
<!-- Defines infrastructure automation and deployment practices -->
Infrastructure as Code must follow these principles:
- Use Helm charts for packaging and deploying applications to Kubernetes
- Generate Helm charts using AI tools (Gordon, kubectl-ai, kagent), not manually
- Use kubectl-ai for generating Kubernetes commands for deployments, services, scaling, and troubleshooting
- Use kagent for cluster health checks, optimization, and debugging
- Implement Agentic Dev Stack workflow: Spec → Plan → Tasks → Implementation via AI tools
- Use parameterized Helm values files for environment-specific configurations
- Implement proper service discovery between frontend and backend in Kubernetes
<!-- This ensures automated, reproducible, and AI-assisted infrastructure management -->

## Technology Stack Requirements
<!-- Specifies approved technologies and forbidden alternatives -->

Backend: FastAPI + SQLModel + Python 3.11+ with Neon Serverless PostgreSQL
Forbidden: Do NOT use Prisma, Drizzle, TypeORM, SQLAlchemy raw, JWT libraries other than PyJWT

Frontend: Next.js 16+ App Router + TypeScript + Tailwind
Forbidden: Do NOT use CSS modules / styled-components, avoid client components unless necessary

AI Agent: Cohere API for natural language processing and tool calling
Forbidden: Do NOT bypass authentication for AI endpoints, do not allow cross-user data access via AI

Containerization: Docker with AI-assisted Dockerfile generation via Gordon
Forbidden: Do NOT write Dockerfiles manually, do not use unsupported base images

Kubernetes: Minikube for local deployment with Helm charts generated by AI tools
Forbidden: Do NOT deploy to cloud providers, do not write Helm charts manually, do not use stateful deployments

Security: Better Auth + JWT tokens with BETTER_AUTH_SECRET environment variable stored in Kubernetes Secrets
Forbidden: Do NOT bypass authentication requirements or allow cross-user access, do not expose secrets in plain text

AI Tools: Gordon (docker ai), kubectl-ai, kagent for infrastructure automation
Forbidden: Do NOT rely solely on manual configuration, do not ignore AI-assisted tools when available

## Development Workflow
<!-- Defines the mandatory development process -->

1. Specification First: Always read the relevant spec file in @specs/ before starting work
2. Backend Implementation: Complete backend models, routes, and middleware before frontend
3. Frontend Implementation: Develop frontend components and pages after backend completion
4. Quality Assurance: Add error handling and loading states as standard practice
5. Responsive Design: Ensure mobile responsiveness using Tailwind CSS
6. Security Compliance: Verify all endpoints properly authenticate and authorize
7. AI Agent Integration: Implement AI agent functionality with proper tool integration and user isolation
8. Containerization: Use Gordon to generate Dockerfiles for all services
9. Kubernetes Deployment: Use AI tools to generate Helm charts and deploy to Minikube
10. Infrastructure Validation: Verify all Kubernetes resources are properly configured and secured

## Governance
<!-- Constitution governs all development activities -->

This constitution supersedes all other practices and guidelines. All code changes must comply with these principles.
Amendments require explicit documentation, approval, and migration plan when applicable.
All pull requests and reviews must verify constitutional compliance before merging.
Complexity must be justified against simpler alternatives before implementation.
Use specifications in the specs/ directory for detailed feature development guidance.
Containerization and Kubernetes deployment must leverage AI tools as specified in the principles.

**Version**: 1.3.0 | **Ratified**: 2026-01-14 | **Last Amended**: 2026-01-29