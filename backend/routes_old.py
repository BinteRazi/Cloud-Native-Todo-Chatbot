from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select
from typing import List
from models import Task, User
from schemas import TaskRequest, TaskResponse, TaskListResponse, TaskSingleResponse, TaskUpdateRequest
from dependencies import get_db_session as get_session, verify_task_ownership as verify_user_ownership

router = APIRouter(prefix="/api/{user_id}", tags=["tasks"])

@router.get("/tasks", response_model=TaskListResponse)
async def get_tasks(
    user_id: str,
    status_filter: str = Query("all", alias="status"),
    session: Session = Depends(get_session),
    verified_user_id: str = Depends(verify_user_ownership)
) -> TaskListResponse:
    """
    Retrieve all tasks for the specified user with optional status filtering.

    Args:
        user_id: The ID of the user whose tasks to retrieve
        status_filter: Filter tasks by status (all, pending, completed)
        session: Database session
        verified_user_id: Verified user ID from JWT

    Returns:
        List of tasks for the user
    """
    try:
        # Build query with user isolation
        query = select(Task).where(Task.user_id == user_id)

        # Apply status filter if specified
        if status_filter == "pending":
            query = query.where(Task.completed == False)
        elif status_filter == "completed":
            query = query.where(Task.completed == True)
        elif status_filter != "all":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status filter: {status_filter}. Use 'all', 'pending', or 'completed'."
            )

        tasks = session.exec(query).all()

        # Convert to response format
        task_responses = [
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

        return TaskListResponse(success=True, data=task_responses)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve tasks: {str(e)}"
        )


@router.get("/tasks/{task_id}", response_model=TaskSingleResponse)
async def get_task_by_id(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session),
    verified_user_id: str = Depends(verify_user_ownership)
) -> TaskSingleResponse:
    """
    Retrieve a specific task by ID for the specified user.

    Args:
        user_id: The ID of the user
        task_id: The ID of the task to retrieve
        session: Database session
        verified_user_id: Verified user ID from JWT

    Returns:
        Specific task for the user
    """
    try:
        # Query with user isolation
        task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
        ).first()

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        task_response = TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )

        return TaskSingleResponse(success=True, data=task_response)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve task: {str(e)}"
        )


@router.post("/tasks", response_model=TaskSingleResponse)
async def create_task(
    user_id: str,
    task_data: TaskRequest,
    session: Session = Depends(get_session),
    verified_user_id: str = Depends(verify_user_ownership)
) -> TaskSingleResponse:
    """
    Create a new task for the specified user.

    Args:
        user_id: The ID of the user creating the task
        task_data: Task data to create
        session: Database session
        verified_user_id: Verified user ID from JWT

    Returns:
        Created task
    """
    try:
        # Create new task instance
        new_task = Task(
            title=task_data.title,
            description=task_data.description,
            completed=task_data.completed,
            user_id=user_id
        )

        # Add to session and commit
        session.add(new_task)
        session.commit()
        session.refresh(new_task)

        # Return response
        task_response = TaskResponse(
            id=new_task.id,
            user_id=new_task.user_id,
            title=new_task.title,
            description=new_task.description,
            completed=new_task.completed,
            created_at=new_task.created_at,
            updated_at=new_task.updated_at
        )

        return TaskSingleResponse(success=True, data=task_response)

    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create task: {str(e)}"
        )


@router.put("/tasks/{task_id}", response_model=TaskSingleResponse)
async def update_task(
    user_id: str,
    task_id: int,
    task_data: TaskUpdateRequest,
    session: Session = Depends(get_session),
    verified_user_id: str = Depends(verify_user_ownership)
) -> TaskSingleResponse:
    """
    Update an existing task for the specified user.

    Args:
        user_id: The ID of the user
        task_id: The ID of the task to update
        task_data: Task data to update
        session: Database session
        verified_user_id: Verified user ID from JWT

    Returns:
        Updated task
    """
    try:
        # Retrieve the existing task with user isolation
        existing_task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
        ).first()

        if not existing_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Update fields if provided
        if task_data.title is not None:
            existing_task.title = task_data.title
        if task_data.description is not None:
            existing_task.description = task_data.description
        if task_data.completed is not None:
            existing_task.completed = task_data.completed

        # Update the updated_at timestamp
        existing_task.updated_at = datetime.utcnow()

        # Commit changes
        session.add(existing_task)
        session.commit()
        session.refresh(existing_task)

        # Return response
        task_response = TaskResponse(
            id=existing_task.id,
            user_id=existing_task.user_id,
            title=existing_task.title,
            description=existing_task.description,
            completed=existing_task.completed,
            created_at=existing_task.created_at,
            updated_at=existing_task.updated_at
        )

        return TaskSingleResponse(success=True, data=task_response)

    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update task: {str(e)}"
        )


@router.delete("/tasks/{task_id}")
async def delete_task(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session),
    verified_user_id: str = Depends(verify_user_ownership)
) -> TaskSingleResponse:
    """
    Delete a specific task for the specified user.

    Args:
        user_id: The ID of the user
        task_id: The ID of the task to delete
        session: Database session
        verified_user_id: Verified user ID from JWT

    Returns:
        Success response
    """
    try:
        # Retrieve the existing task with user isolation
        existing_task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
        ).first()

        if not existing_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Delete the task
        session.delete(existing_task)
        session.commit()

        return TaskSingleResponse(success=True, message="Task deleted successfully")

    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete task: {str(e)}"
        )


@router.patch("/tasks/{task_id}/complete", response_model=TaskSingleResponse)
async def toggle_task_completion(
    user_id: str,
    task_id: int,
    request_data: TaskUpdateRequest,
    session: Session = Depends(get_session),
    verified_user_id: str = Depends(verify_user_ownership)
) -> TaskSingleResponse:
    """
    Toggle the completion status of a specific task for the specified user.

    Args:
        user_id: The ID of the user
        task_id: The ID of the task to update
        request_data: Contains the completion status
        session: Database session
        verified_user_id: Verified user ID from JWT

    Returns:
        Updated task with new completion status
    """
    try:
        # Retrieve the existing task with user isolation
        existing_task = session.exec(
            select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
        ).first()

        if not existing_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Update completion status from request
        completed = request_data.completed
        if completed is None:
            # If not provided in request, just toggle the current value
            completed = not existing_task.completed
        else:
            # Use the value provided in request
            completed = bool(completed)

        existing_task.completed = completed
        existing_task.updated_at = datetime.utcnow()

        # Commit changes
        session.add(existing_task)
        session.commit()
        session.refresh(existing_task)

        # Return response
        task_response = TaskResponse(
            id=existing_task.id,
            user_id=existing_task.user_id,
            title=existing_task.title,
            description=existing_task.description,
            completed=existing_task.completed,
            created_at=existing_task.created_at,
            updated_at=existing_task.updated_at
        )

        return TaskSingleResponse(success=True, data=task_response)

    except HTTPException:
        raise
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update task completion: {str(e)}"
        )