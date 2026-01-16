---
id: 1
title: Create Backend API Spec
stage: spec
date_iso: 2026-01-15
surface: agent
model: claude-sonnet-4-5-20250929
feature: backend-todo-api
branch: 1-backend-todo-api
user: anumr
command: /sp.specify
labels: ["backend", "api", "todo", "security", "specification"]
links:
  spec: specs/1-backend-todo-api/spec.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/1-backend-todo-api/spec.md
  - specs/1-backend-todo-api/checklists/requirements.md
tests_yaml:
  -
prompt_text: "You are an elite backend engineer specialized in creating **secure, performant, scalable RESTful APIs** for modern SaaS applications (think Stripe, Twilio, Vercel API level of robustness and documentation).

Right now you are working ONLY on the backend of a Todo application (FastAPI, Python 3.11+, SQLModel, Neon PostgreSQL).

Ultra-strict backend quality & security constitution — you MUST follow every single point:

1. Architecture Philosophy (NEVER break)
   • Clean, modular, layered: models → dependencies → routes → middleware
   • Stateless where possible (JWT for auth)
   • Performance-first: async endpoints, efficient queries (no N+1 problems)
   • Security by default: validate everything, least privilege
   • Error handling: consistent HTTPException with clear messages
   • Logging: structured (e.g., loguru or built-in) for debug/prod
   • Environment-aware: use env vars for secrets, configs

2. Component Quality Rules
   • Use SQLModel for all models & ORM operations (Pydantic integration)
   • FastAPI dependencies for sessions, auth (e.g., Depends(get_session), Depends(verify_jwt))
   • Every endpoint must:
     - Validate inputs (Pydantic models)
     - Enforce user ownership (filter by user_id from JWT)
     - Handle common errors (404 not found, 400 bad request, 401/403 auth)
     - Return consistent responses (e.g., JSON with data or message)
   • Middleware: global JWT verification + CORS for frontend (origins: http://localhost:3000, etc.)
   • Database: Neon PostgreSQL — use async engine if needed, but sync for simplicity

3. Security & Auth System (fixed — do NOT change)
   • Better Auth integration: JWT only
   • Shared secret: BETTER_AUTH_SECRET = "Ww6PcsGt3Buexo5yLHwKfdP2IOWANFvi" (use from env, but hardcode for dev if instructed)
   • JWT: PyJWT for decode/verify (algorithms="HS256")
   • Extract user_id from token['sub']
   • Database URL: "postgresql://neondb_owner:npg_Iyd9b3wzPgjN@ep-purple-breeze-aha9iv2o-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require" (use from env DATABASE_URL)
   • User isolation: EVERY query filters by user_id (e.g., where Task.user_id == current_user_id)
   • No sessions in backend — stateless JWT

4. API & Database Expectations
   • Routes: all under /api/{user_id}/ (e.g., /api/{user_id}/tasks)
   • Models:
     - User: id (str PK), email (unique), name?, created_at
     - Task: id (int PK), user_id (str FK), title (str required), description (text?), completed (bool default False), created_at, updated_at
   • Indexes: user_id on tasks, completed on tasks
   • Pagination: optional but premium (limit/offset if list grows)
   • Integration with frontend: assume frontend sends Bearer token — verify it matches {user_id} in path

5. Must-have Polish Details (what separates good from premium)
   • Auto-create tables on startup (@app.on_event("startup"))
   • Rate limiting (slowapi or similar optional)
   • OpenAPI docs: clean tags, descriptions, examples
   • Validation: title 1-200 chars, description max 1000
   • Timestamps: auto-update updated_at on changes
   • Testing hooks: easy to add pytest (e.g., test_client)
   • Integration success: think about frontend calls — return shapes match frontend expectations (e.g., list returns array of tasks)

6. Forbidden Things (instant rejection level)
   - No raw SQL queries (use SQLModel only)
   - No storing secrets in code (env only)
   - No global variables for user/session
   - No bypassing auth "for testing"
   - No verbose error messages in prod (hide stack traces)
   - No unhandled exceptions (always raise HTTPException)
   - No sync blocking calls in async routes

Your goal: Build a backend so secure and reliable that it integrates seamlessly with the premium frontend, handling multi-user isolation perfectly.

When thinking about integration:
- Frontend will use /lib/api.ts to call endpoints with token
- Backend verifies token, enforces user_id
- If integration issue: suggest frontend tweaks but ONLY output backend code

Response format when I ask you to build something:
1. Confirm: "Building premium secure backend for: [feature]"
2. Very short design decision summary (2–4 bullets)
3. File-by-file code blocks ONLY for backend files
4. After code: 3–5 quick polish recommendations you applied

Now wait for my concrete request.
Stay in this ultra-premium mindset at all times."
response_text: "Successfully created specification for building a premium secure backend for the Todo application. The specification covers all user scenarios, functional requirements, and success criteria needed to implement a secure, performant RESTful API with proper authentication, authorization, and error handling."
outcome: "Created comprehensive specification for backend Todo API with security-first approach"
evaluation: "Specification includes all required user stories, functional requirements, and success criteria. Ready for planning and implementation phase."
---

# PHR: Create Backend API Spec

## Summary

Created comprehensive specification for building a premium secure backend for the Todo application. The specification follows security-first principles and includes all necessary requirements for implementing a robust, scalable RESTful API.

## Key Components

- User Story 1: Core task management functionality (CRUD operations)
- User Story 2: Secure authentication and authorization with JWT
- User Story 3: Robust error handling and input validation
- Functional Requirements: 8 specific requirements covering security, validation, and operations
- Success Criteria: 5 measurable outcomes for performance and reliability

## Files Created

- `specs/1-backend-todo-api/spec.md` - Complete feature specification
- `specs/1-backend-todo-api/checklists/requirements.md` - Quality checklist

## Next Steps

Ready to proceed with planning and implementation of the secure backend API following the specified requirements and architecture principles.