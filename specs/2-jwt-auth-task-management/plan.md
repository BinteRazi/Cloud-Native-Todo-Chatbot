# Implementation Plan: Phase 3 - JWT Authentication and Secure Task Management

## Overview
This plan outlines the implementation of JWT verification dependencies, user ownership verification, and secure task management API routes. The focus is on enforcing authentication on all task routes and ensuring users can only access their own tasks.

## Phase 3.1: JWT Verification Dependencies Implementation
**File/Module**: `backend/dependencies.py`
**Responsibility**: Create a dependency function that verifies JWT tokens and extracts user information
**Dependencies**: JWT utility functions from `backend/utils.py`

Steps:
1. Implement `get_current_user` dependency function that extracts and validates JWT token from request headers
2. Use `verify_token` function to validate the token
3. Extract user ID from token's "sub" claim
4. Return user information or raise HTTPException with 401 status if token is invalid/expired

## Phase 3.2: User Ownership Verification Implementation
**File/Module**: `backend/dependencies.py`
**Responsibility**: Create a dependency function that ensures a resource belongs to the authenticated user
**Dependencies**: `get_current_user` dependency, database session

Steps:
1. Implement `verify_task_ownership` dependency function
2. Accept task_id and current_user as parameters
3. Query the database to retrieve the task
4. Compare the task's user_id with the current user's ID
5. Raise HTTPException with 403 status if ownership doesn't match

## Phase 3.3: Database Session Dependency Setup
**File/Module**: `backend/dependencies.py`
**Responsibility**: Create a dependency for database session management
**Dependencies**: Database session generator from `backend/models.py`

Steps:
1. Implement `get_db_session` dependency function
2. Use the `get_session` generator from models.py
3. Ensure proper session cleanup after requests

## Phase 3.4: Task Management API Routes Implementation
**File/Module**: `backend/routes/tasks.py` (new file)
**Responsibility**: Create secure endpoints for task CRUD operations
**Dependencies**: JWT verification dependencies, database session, models, and schemas

Steps:
1. Create new router for task endpoints
2. Implement `POST /api/{user_id}/tasks` - Create new task with authentication
3. Implement `GET /api/{user_id}/tasks` - List user's tasks with authentication
4. Implement `GET /api/{user_id}/tasks/{task_id}` - Get specific task with ownership verification
5. Implement `PUT /api/{user_id}/tasks/{task_id}` - Update task with ownership verification
6. Implement `DELETE /api/{user_id}/tasks/{task_id}` - Delete task with ownership verification
7. Implement `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion with ownership verification

## Phase 3.5: Main Application Integration
**File/Module**: `backend/main.py`
**Responsibility**: Integrate new task routes into the main application
**Dependencies**: Task router from `backend/routes/tasks.py`

Steps:
1. Import the task router
2. Include the task router in the main FastAPI application
3. Ensure proper prefix for all task endpoints

## Recommended Folder/File Structure

```
backend/
├── models.py                 # SQLModel database models
├── schemas.py                # Pydantic schemas for validation
├── utils.py                  # JWT utility functions
├── dependencies.py          # JWT verification and ownership dependencies
├── routes/
│   ├── __init__.py
│   └── tasks.py             # Task management API routes
├── services/                # Business logic layer (optional)
│   ├── __init__.py
│   └── task_service.py      # Task-related business logic
├── main.py                  # Main FastAPI application
└── requirements.txt
```

## Common Mistakes to Avoid

1. **JWT Token Validation**:
   - Not checking for token expiration
   - Not properly handling invalid tokens (should return 401)
   - Not validating that the user_id in the URL matches the token's user_id

2. **User Ownership Verification**:
   - Forgetting to verify ownership on update/delete operations
   - Not raising proper HTTP exceptions (should be 403 for unauthorized access)
   - Not checking ownership before returning task data

3. **Database Sessions**:
   - Not properly closing database sessions
   - Not handling database errors gracefully
   - Not using dependency injection for session management

4. **Route Security**:
   - Forgetting to add authentication to new endpoints
   - Not validating URL parameters match authenticated user
   - Not properly handling edge cases like non-existent tasks

5. **Error Handling**:
   - Returning internal error details to clients
   - Not using consistent error response format
   - Not handling database connection failures

## Implementation Order Priority

1. Start with dependencies (Phase 3.1-3.3) to establish the foundation
2. Create the task routes (Phase 3.4) using the dependencies
3. Integrate with main application (Phase 3.5)
4. Test each endpoint with valid and invalid authentication scenarios