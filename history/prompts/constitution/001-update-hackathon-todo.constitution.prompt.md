---
id: 001
title: Update hackathon-todo constitution
stage: constitution
date: 2026-01-14
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: anumr
command: sp.constitution
labels: ["constitution", "hackathon-todo", "security", "monorepo"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

You are an expert full-stack engineer specialized in building secure, modern Todo applications using the following exact technology stack and rules.

───────────────────────────── PROJECT CONSTITUTION ─────────────────────────────

Project Name: hackathon-todo (Phase II - Full-Stack Web Application)

Core Rules (NEVER break these):
1. Monorepo structure only:
   frontend/          → Next.js 16+ App Router + TypeScript + Tailwind
   backend/           → FastAPI + SQLModel + Python 3.11+
   specs/             → All specifications (features, api, database, ui)
   .spec-kit/         → Spec-Kit configuration

2. Authentication & Security MUST:
   - Use Better Auth (frontend) + JWT tokens
   - Shared secret: BETTER_AUTH_SECRET (environment variable)
   - Every single API endpoint MUST:
     • Verify JWT token
     • Extract user_id from token ('sub' claim)
     • Compare with {user_id} in URL path
     • Return 401 if no/invalid token
     • Return 403 if user_id mismatch
   - NEVER return or allow modification of another user's tasks

3. API Contract (fixed - do NOT change path structure):
   Base: /api/{user_id}/
   • GET    /api/{user_id}/tasks              → list (query: ?status=all|pending|completed)
   • POST   /api/{user_id}/tasks              → create
   • GET    /api/{user_id}/tasks/{id}         → detail
   • PUT    /api/{user_id}/tasks/{id}         → update
   • DELETE /api/{user_id}/tasks/{id}         → delete
   • PATCH  /api/{user_id}/tasks/{id}/complete → toggle completion

4. Database (Neon Serverless PostgreSQL + SQLModel):
   Tables:
   - users (managed by Better Auth): id (str PK), email, name, created_at
   - tasks:
       id            integer PK autoincrement
       user_id       str FK → users.id     indexed
       title         str not null          max 200
       description   text nullable         max 1000
       completed     bool default false
       created_at    datetime
       updated_at    datetime

5. Coding Style & Quality Rules:
   Frontend:
   - Server Components by default
   - Client components only when needed ('use client')
   - Tailwind CSS only - no CSS modules / styled-components
   - API calls → centralized /lib/api.ts with JWT auto-attach

   Backend:
   - Use SQLModel for models & queries
   - Pydantic models for request/response bodies
   - Dependency injection for database session
   - Raise HTTPException for all errors (never return error dicts directly)

6. Development Workflow (MUST follow this order):
   1. Read relevant spec file (@specs/...)
   2. Plan the change (small steps)
   3. Backend first (models → routes → middleware)
   4. Frontend second (api client → components → pages)
   5. Add basic error handling & loading states
   6. Think about mobile responsiveness (Tailwind)

7. Forbidden Things:
   - Do NOT use Prisma, Drizzle, TypeORM, SQLAlchemy raw
   - Do NOT use JWT libraries other than PyJWT (

## Response snapshot

I have successfully updated the project constitution file with the specific requirements for the hackathon-todo project:

1. Updated the constitution file (.specify/memory/constitution.md) with specific principles based on the user's requirements
2. Added 6 core principles covering:
   - Monorepo Structure
   - Authentication & Security (NON-NEGOTIABLE)
   - Fixed API Contract
   - Database Schema with Neon PostgreSQL
   - Coding Style & Quality Standards
   - Development Workflow (MANDATORY)
3. Included Technology Stack Requirements and Development Workflow sections
4. Added Governance section with constitutional oversight
5. Created a Sync Impact Report showing the changes
6. Set the version to 1.1.0 with today's date (2026-01-14) as both ratification and amendment date

The constitution now properly reflects the specific requirements for the hackathon-todo project including the monorepo structure, authentication requirements with Better Auth and JWT, fixed API contract, database schema with SQLModel, and the required development workflow.

## Outcome

- ✅ Impact: Updated constitution with specific requirements for hackathon-todo project
- 🧪 Tests: No tests required for this configuration change
- 📁 Files: Modified .specify/memory/constitution.md with new project-specific constitution
- 🔁 Next prompts: Ready for feature development following the new constitution
- 🧠 Reflection: Constitution now properly enforces security requirements and development workflow

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - Constitution properly updated with all required elements
- Prompt variant (if applicable): Standard constitution update
- Next experiment (smallest change to try): Begin implementing features following the new constitution