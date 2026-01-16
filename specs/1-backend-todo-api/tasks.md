# Implementation Tasks: Backend Todo API

## Feature Overview
Build a secure, performant FastAPI backend with SQLModel and Neon PostgreSQL that provides full CRUD functionality for tasks with JWT authentication and user isolation.

## Dependencies
- User Story 1 (P1) must be completed before User Stories 2 and 3
- User Story 2 (P1) validates JWT tokens and enforces user isolation
- User Story 3 (P2) handles error scenarios and validation

## Parallel Execution Examples
- [P] tasks can be executed in parallel when they work on different components (models, dependencies, routes)

## Implementation Strategy
Start with User Story 1 (P1) to implement core CRUD functionality, then add authentication/authorization (P1), and finally error handling/validation (P2).

## Phase 1: Setup
- [X] T001 Set up backend directory structure (backend/{models,dependencies,routes,schemas,utils})
- [X] T002 Install required dependencies (FastAPI, SQLModel, PyJWT, etc.) using requirements.txt

## Phase 2: Foundational
- [X] T003 [P] Create SQLModel database models for User and Task entities (backend/models.py)
- [X] T004 [P] Create Pydantic schemas for request/response validation (backend/schemas.py)
- [X] T005 [P] Set up database engine and session management (backend/models.py)
- [X] T006 Create JWT utility functions for token verification (backend/utils.py)

## Phase 3: User Story 1 - Create and Manage Tasks (P1)
**Story Goal**: When a user accesses the Todo application, they should be able to create, read, update, and delete tasks associated with their account. The system must securely authenticate the user and enforce proper authorization to prevent access to other users' tasks.

**Independent Test Criteria**: A logged-in user can create a new task, view their existing tasks, update task details, and delete tasks without accessing other users' data.

- [ ] T007 [P] [US1] Create JWT verification dependency function (backend/dependencies.py)
- [ ] T008 [P] [US1] Create user ownership verification dependency (backend/dependencies.py)
- [ ] T009 [US1] Implement GET /api/{user_id}/tasks endpoint to list user's tasks (backend/routes.py)
- [ ] T010 [US1] Implement GET /api/{user_id}/tasks/{task_id} endpoint to get specific task (backend/routes.py)
- [ ] T011 [US1] Implement POST /api/{user_id}/tasks endpoint to create new task (backend/routes.py)
- [ ] T012 [US1] Implement PUT /api/{user_id}/tasks/{task_id} endpoint to update task (backend/routes.py)
- [ ] T013 [US1] Implement DELETE /api/{user_id}/tasks/{task_id} endpoint to delete task (backend/routes.py)
- [ ] T014 [US1] Implement PATCH /api/{user_id}/tasks/{task_id}/complete endpoint to toggle completion (backend/routes.py)
- [ ] T015 [US1] Test that user can only access their own tasks (integration test)

## Phase 4: User Story 2 - Secure Authentication and Authorization (P1)
**Story Goal**: When a user interacts with the API, their JWT token must be validated to ensure they are properly authenticated and authorized to access the requested resources. The system must prevent unauthorized access and enforce proper user isolation.

**Independent Test Criteria**: Unauthenticated requests are rejected, and authenticated requests only allow access to the user's own data.

- [ ] T016 [US2] Test that requests without JWT token return 401 Unauthorized error
- [ ] T017 [US2] Test that requests with valid JWT token and matching user_id are processed successfully
- [ ] T018 [US2] Test that requests with valid JWT token but mismatched user_id return 403 Forbidden error
- [ ] T019 [US2] Verify JWT token expiration is handled correctly
- [ ] T020 [US2] Test JWT token extraction from 'sub' claim works correctly

## Phase 5: User Story 3 - Robust Error Handling and Validation (P2)
**Story Goal**: When a user makes requests with invalid data or malformed requests, the system should provide clear error messages while maintaining security by not exposing internal details. Input validation should prevent invalid data from being stored.

**Independent Test Criteria**: Invalid requests return appropriate HTTP status codes with clear error messages, while valid requests are processed successfully.

- [ ] T021 [US3] Test that task with invalid title (>200 chars) returns 400 Bad Request with validation error
- [ ] T022 [US3] Test that task with invalid description (>1000 chars) returns 400 Bad Request with validation error
- [ ] T023 [US3] Test that request for non-existent task returns 404 Not Found error
- [ ] T024 [US3] Test that internal server errors return 500 without exposing sensitive details
- [ ] T025 [US3] Verify input validation prevents invalid data from being stored in database

## Phase 6: Polish & Cross-Cutting Concerns
- [ ] T026 [P] Create main FastAPI application with CORS middleware (backend/main.py)
- [ ] T027 [P] Add startup event to auto-create database tables (backend/main.py)
- [ ] T028 [P] Add health check endpoints (backend/main.py)
- [ ] T029 Configure OpenAPI documentation with proper tags and descriptions
- [ ] T030 Test complete API workflow with JWT authentication and CRUD operations
- [ ] T031 Update requirements.txt with all necessary dependencies
- [ ] T032 Add proper error handling with HTTPException throughout all endpoints
- [ ] T033 Verify all endpoints enforce user isolation by filtering by user_id from JWT token
- [ ] T034 Ensure updated_at timestamp is properly updated when records are modified