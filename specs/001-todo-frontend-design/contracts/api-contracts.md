# API Contracts: Todo Frontend Design

## Overview
API contracts for the todo application frontend following the fixed API contract structure defined in the constitution.

## Base URL Pattern
`/api/{user_id}/`

## Authentication
All endpoints require Bearer token authentication with JWT containing user_id in 'sub' claim.

## Endpoints

### 1. List Tasks
- **Method**: GET
- **Endpoint**: `/api/{user_id}/tasks`
- **Description**: Retrieve a list of tasks for the specified user
- **Parameters**:
  - `status` (optional, query): "all" | "pending" | "completed" (default: "all")
- **Headers**:
  - Authorization: Bearer {token}
- **Response**:
  - 200: Array of Task objects
  - 401: Unauthorized (invalid/missing token)
  - 403: Forbidden (user_id mismatch)
  - 500: Internal server error

### 2. Create Task
- **Method**: POST
- **Endpoint**: `/api/{user_id}/tasks`
- **Description**: Create a new task for the specified user
- **Headers**:
  - Authorization: Bearer {token}
  - Content-Type: application/json
- **Body**:
```json
{
  "title": "string (required, max 200)",
  "description": "string | null (optional, max 1000)",
  "completed": "boolean (default: false)"
}
```
- **Response**:
  - 201: Created Task object
  - 400: Bad request (validation error)
  - 401: Unauthorized (invalid/missing token)
  - 403: Forbidden (user_id mismatch)
  - 500: Internal server error

### 3. Get Task Detail
- **Method**: GET
- **Endpoint**: `/api/{user_id}/tasks/{id}`
- **Description**: Retrieve details of a specific task
- **Headers**:
  - Authorization: Bearer {token}
- **Response**:
  - 200: Task object
  - 401: Unauthorized (invalid/missing token)
  - 403: Forbidden (user_id mismatch)
  - 404: Task not found
  - 500: Internal server error

### 4. Update Task
- **Method**: PUT
- **Endpoint**: `/api/{user_id}/tasks/{id}`
- **Description**: Update an existing task
- **Headers**:
  - Authorization: Bearer {token}
  - Content-Type: application/json
- **Body**:
```json
{
  "title": "string (required, max 200)",
  "description": "string | null (optional, max 1000)",
  "completed": "boolean"
}
```
- **Response**:
  - 200: Updated Task object
  - 400: Bad request (validation error)
  - 401: Unauthorized (invalid/missing token)
  - 403: Forbidden (user_id mismatch)
  - 404: Task not found
  - 500: Internal server error

### 5. Delete Task
- **Method**: DELETE
- **Endpoint**: `/api/{user_id}/tasks/{id}`
- **Description**: Delete a specific task
- **Headers**:
  - Authorization: Bearer {token}
- **Response**:
  - 204: No content (successfully deleted)
  - 401: Unauthorized (invalid/missing token)
  - 403: Forbidden (user_id mismatch)
  - 404: Task not found
  - 500: Internal server error

### 6. Toggle Task Completion
- **Method**: PATCH
- **Endpoint**: `/api/{user_id}/tasks/{id}/complete`
- **Description**: Toggle the completion status of a task
- **Headers**:
  - Authorization: Bearer {token}
  - Content-Type: application/json
- **Body**:
```json
{
  "completed": "boolean"
}
```
- **Response**:
  - 200: Updated Task object
  - 400: Bad request (validation error)
  - 401: Unauthorized (invalid/missing token)
  - 403: Forbidden (user_id mismatch)
  - 404: Task not found
  - 500: Internal server error

## Common Response Formats

### Success Response
```json
{
  "success": true,
  "data": { /* actual data */ }
}
```

### Error Response
```json
{
  "success": false,
  "error": "Error message",
  "code": "ERROR_CODE"
}
```

## Task Object Format
```json
{
  "id": "string",
  "title": "string",
  "description": "string | null",
  "completed": "boolean",
  "createdAt": "ISO date string",
  "updatedAt": "ISO date string",
  "userId": "string"
}
```

## Request/Response Headers
- Content-Type: application/json (for POST, PUT, PATCH)
- Authorization: Bearer {jwt_token} (for all authenticated requests)
- Accept: application/json