from sqlmodel import Session, select
from typing import List, Optional
from models import Task, User
from schemas import TaskRequest, TaskUpdateRequest, TaskResponse


class TaskService:
    """
    Service layer for task-related business logic.
    Handles all database operations and business rules for tasks.
    """

    @staticmethod
    def create_task(db_session: Session, user_id: str, task_data: TaskRequest) -> TaskResponse:
        """
        Create a new task for a user.

        Args:
            db_session: Database session for operations
            user_id: ID of the user creating the task
            task_data: Task data from request

        Returns:
            Created task as TaskResponse
        """
        # Create task instance
        task = Task(
            title=task_data.title,
            description=task_data.description,
            completed=task_data.completed,
            user_id=user_id
        )

        # Add to session and commit
        db_session.add(task)
        db_session.commit()
        db_session.refresh(task)

        # Convert to response schema
        return TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )

    @staticmethod
    def get_user_tasks(db_session: Session, user_id: str) -> List[TaskResponse]:
        """
        Get all tasks for a specific user.

        Args:
            db_session: Database session for operations
            user_id: ID of the user whose tasks to retrieve

        Returns:
            List of tasks as TaskResponse objects
        """
        # Query tasks for the specific user
        statement = select(Task).where(Task.user_id == user_id)
        tasks = db_session.exec(statement).all()

        # Convert to response schemas
        return [
            TaskResponse(
                id=task.id,
                user_id=task.user_id,
                title=task.title,
                description=task.description,
                completed=task.completed,
                created_at=task.created_at,
                updated_at=task.updated_at
            )
            for task in tasks
        ]

    @staticmethod
    def get_task_by_id(db_session: Session, task_id: int) -> Optional[TaskResponse]:
        """
        Get a specific task by its ID.

        Args:
            db_session: Database session for operations
            task_id: ID of the task to retrieve

        Returns:
            Task as TaskResponse object or None if not found
        """
        # Query task by ID
        task = db_session.get(Task, task_id)

        if task is None:
            return None

        # Convert to response schema
        return TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )

    @staticmethod
    def update_task(db_session: Session, task_id: int, task_update: TaskUpdateRequest) -> Optional[TaskResponse]:
        """
        Update a specific task.

        Args:
            db_session: Database session for operations
            task_id: ID of the task to update
            task_update: Updated task data

        Returns:
            Updated task as TaskResponse object or None if not found
        """
        # Get the existing task
        task = db_session.get(Task, task_id)

        if task is None:
            return None

        # Update fields if provided in the request
        if task_update.title is not None:
            task.title = task_update.title
        if task_update.description is not None:
            task.description = task_update.description
        if task_update.completed is not None:
            task.completed = task_update.completed

        # Update the updated_at timestamp
        from datetime import datetime
        task.updated_at = datetime.utcnow()

        # Commit changes
        db_session.add(task)
        db_session.commit()
        db_session.refresh(task)

        # Convert to response schema
        return TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )

    @staticmethod
    def delete_task(db_session: Session, task_id: int) -> bool:
        """
        Delete a specific task.

        Args:
            db_session: Database session for operations
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        # Get the existing task
        task = db_session.get(Task, task_id)

        if task is None:
            return False

        # Delete the task
        db_session.delete(task)
        db_session.commit()

        return True

    @staticmethod
    def toggle_task_completion(db_session: Session, task_id: int, completed: bool) -> Optional[TaskResponse]:
        """
        Toggle the completion status of a task.

        Args:
            db_session: Database session for operations
            task_id: ID of the task to update
            completed: New completion status

        Returns:
            Updated task as TaskResponse object or None if not found
        """
        # Get the existing task
        task = db_session.get(Task, task_id)

        if task is None:
            return None

        # Update completion status
        task.completed = completed

        # Update the updated_at timestamp
        from datetime import datetime
        task.updated_at = datetime.utcnow()

        # Commit changes
        db_session.add(task)
        db_session.commit()
        db_session.refresh(task)

        # Convert to response schema
        return TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )