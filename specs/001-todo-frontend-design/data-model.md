# Data Model: Todo Frontend Design

## Core Entities

### Task
Represents a user's to-do item with properties like title, description, completion status, and timestamps.

**Fields**:
- `id`: string (unique identifier)
- `title`: string (required, max 200 characters)
- `description`: string | null (optional, max 1000 characters)
- `completed`: boolean (default: false)
- `createdAt`: Date (timestamp when task was created)
- `updatedAt`: Date (timestamp when task was last updated)
- `userId`: string (foreign key linking to user)

**Validation Rules**:
- Title must be 1-200 characters
- Description must be 0-1000 characters if provided
- Completed must be boolean
- createdAt and updatedAt must be valid dates

**State Transitions**:
- Pending → Completed (when user marks task as complete)
- Completed → Pending (when user unmarks task completion)

### FilterState
Represents the current filtering criteria applied to the task list.

**Fields**:
- `status`: "all" | "pending" | "completed" (default: "all")
- `searchQuery`: string | null (default: null)

**Validation Rules**:
- Status must be one of the allowed values
- Search query must be a string if provided

### Theme
Represents the visual appearance settings (light/dark mode) with associated color palettes.

**Fields**:
- `mode`: "light" | "dark" (default: "system")
- `isDark`: boolean (computed based on mode and system preference)

**Validation Rules**:
- Mode must be one of the allowed values

## Relationships

- **User → Task**: One-to-many (one user can have many tasks)
- **FilterState**: Standalone entity managing UI state
- **Theme**: Standalone entity managing visual appearance

## API Data Transfer Objects

### TaskRequest
Used for creating/updating tasks via API

**Fields**:
- `title`: string
- `description`: string | null
- `completed`: boolean

### TaskResponse
Received from API when fetching tasks

**Fields**:
- `id`: string
- `title`: string
- `description`: string | null
- `completed`: boolean
- `createdAt`: string (ISO date format)
- `updatedAt`: string (ISO date format)
- `userId`: string

## UI State Models

### TaskFormData
Used for task form state management

**Fields**:
- `title`: string
- `description`: string
- `isSubmitting`: boolean
- `error`: string | null

### TaskListState
Used for managing the task list UI state

**Fields**:
- `tasks`: Task[]
- `loading`: boolean
- `error`: string | null
- `filter`: FilterState