# Feature Specification: Build Premium Secure Backend for Todo Application

**Feature Branch**: `1-backend-todo-api`
**Created**: 2026-01-15
**Status**: Draft
**Input**: You are an elite backend engineer specialized in creating **secure, performant, scalable RESTful APIs** for modern SaaS applications (think Stripe, Twilio, Vercel API level of robustness and documentation).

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
Stay in this ultra-premium mindset at all times.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and Manage Tasks (Priority: P1)

When a user accesses the Todo application, they should be able to create, read, update, and delete tasks associated with their account. The system must securely authenticate the user and enforce proper authorization to prevent access to other users' tasks.

**Why this priority**: This is the core functionality of the Todo application and enables the primary user workflow.

**Independent Test**: A logged-in user can create a new task, view their existing tasks, update task details, and delete tasks without accessing other users' data.

**Acceptance Scenarios**:

1. **Given** user is authenticated with a valid JWT token, **When** user makes API call to create a task, **Then** task is created with user_id matching the token and returned successfully
2. **Given** user has tasks in their account, **When** user requests to list their tasks, **Then** only tasks belonging to the user are returned
3. **Given** user owns a specific task, **When** user updates the task, **Then** task is updated and returned successfully
4. **Given** user attempts to access another user's task, **When** user makes API request with mismatched user_id, **Then** system returns 403 Forbidden error

---

### User Story 2 - Secure Authentication and Authorization (Priority: P1)

When a user interacts with the API, their JWT token must be validated to ensure they are properly authenticated and authorized to access the requested resources. The system must prevent unauthorized access and enforce proper user isolation.

**Why this priority**: Security is paramount for protecting user data and preventing cross-user data access.

**Independent Test**: Unauthenticated requests are rejected, and authenticated requests only allow access to the user's own data.

**Acceptance Scenarios**:

1. **Given** request lacks valid JWT token, **When** user makes API call, **Then** system returns 401 Unauthorized error
2. **Given** request has valid JWT token, **When** user makes API call with matching user_id, **Then** request is processed successfully
3. **Given** request has valid JWT token, **When** user makes API call with mismatched user_id, **Then** system returns 403 Forbidden error

---

### User Story 3 - Robust Error Handling and Validation (Priority: P2)

When a user makes requests with invalid data or malformed requests, the system should provide clear error messages while maintaining security by not exposing internal details. Input validation should prevent invalid data from being stored.

**Why this priority**: Proper error handling enhances user experience and prevents system vulnerabilities.

**Independent Test**: Invalid requests return appropriate HTTP status codes with clear error messages, while valid requests are processed successfully.

**Acceptance Scenarios**:

1. **Given** user submits task with invalid title, **When** user creates task, **Then** system returns 400 Bad Request with validation error
2. **Given** user requests non-existent task, **When** user retrieves task, **Then** system returns 404 Not Found error
3. **Given** system encounters internal error, **When** error occurs, **Then** system returns 500 Internal Server Error without exposing sensitive details

---

### Edge Cases

- What happens when the database is temporarily unavailable?
- How does the system handle extremely large request payloads?
- What occurs when JWT token expires during a request?
- How does the system handle concurrent updates to the same task?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST validate JWT tokens from incoming requests and extract user_id from 'sub' claim
- **FR-002**: System MUST enforce user isolation by filtering all queries by user_id from JWT token
- **FR-003**: System MUST validate all input data (title 1-200 chars, description max 1000 chars)
- **FR-004**: System MUST provide CRUD operations for tasks under /api/{user_id}/tasks endpoint
- **FR-005**: System MUST return consistent JSON responses with success/error indicators
- **FR-006**: System MUST handle authentication errors with 401 status and authorization errors with 403 status
- **FR-007**: System MUST auto-generate timestamps for created_at and updated_at fields
- **FR-008**: System MUST update updated_at timestamp when records are modified

### Key Entities *(include if feature involves data)*

- **User**: Represents application user with id (string), email (unique), name, created_at timestamp
- **Task**: Represents user's task with id (integer), user_id (foreign key), title (required), description (optional), completed (boolean), created_at, updated_at timestamps

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: API endpoints return responses within 500ms under normal load conditions
- **SC-002**: All API endpoints properly validate JWT tokens and enforce user isolation
- **SC-003**: Input validation prevents invalid data from being stored in the database
- **SC-004**: System handles at least 95% of requests successfully with appropriate HTTP status codes
- **SC-005**: Database operations complete successfully with proper indexing for performance