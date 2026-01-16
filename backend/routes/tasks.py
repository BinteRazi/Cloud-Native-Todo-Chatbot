from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session
from dependencies import get_current_user, verify_task_ownership, verify_user_id_match, get_db_session
from services.task_service import TaskService
from schemas import TaskListResponse, TaskSingleResponse, ApiResponse, TaskRequest, TaskUpdateRequest, ToggleCompletionRequest
from models import Task

router = APIRouter(prefix="/api/{user_id}", tags=["tasks"])


@router.get("/tasks", response_model=TaskListResponse)
def list_user_tasks(
    user_id: str,
    current_user: dict = Depends(get_current_user),
    verified_user_id: str = Depends(verify_user_id_match),
    db_session: Session = Depends(get_db_session)
) -> TaskListResponse:
    """
    Get all tasks for the authenticated user.

    Args:
        user_id: The ID of the user whose tasks to retrieve
        current_user: The currently authenticated user (from JWT)
        verified_user_id: Verified user ID that matches JWT (from dependency)
        db_session: Database session for operations

    Returns:
        TaskListResponse containing list of user's tasks
    """
    # Get all tasks for the user
    tasks = TaskService.get_user_tasks(db_session=db_session, user_id=user_id)

    return TaskListResponse(
        success=True,
        data=tasks,
        message=f"Successfully retrieved {len(tasks)} tasks for user {user_id}"
    )


@router.get("/tasks/{task_id}", response_model=TaskSingleResponse)
def get_specific_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(get_current_user),
    verified_user_id: str = Depends(verify_user_id_match),
    task: Task = Depends(verify_task_ownership),
    db_session: Session = Depends(get_db_session)
) -> TaskSingleResponse:
    """
    Get a specific task by ID for the authenticated user.

    Args:
        user_id: The ID of the user requesting the task
        task_id: The ID of the task to retrieve
        current_user: The currently authenticated user (from JWT)
        verified_user_id: Verified user ID that matches JWT (from dependency)
        task: The task object verified to belong to the user (from dependency)
        db_session: Database session for operations

    Returns:
        TaskSingleResponse containing the requested task
    """
    # Get the specific task
    task_response = TaskService.get_task_by_id(db_session=db_session, task_id=task_id)

    if task_response is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify the task belongs to the user
    if task_response.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this task"
        )

    return TaskSingleResponse(
        success=True,
        data=task_response,
        message=f"Successfully retrieved task {task_id}"
    )


@router.post("/tasks", response_model=TaskSingleResponse)
def create_task(
    user_id: str,
    task_request: TaskRequest,
    current_user: dict = Depends(get_current_user),
    verified_user_id: str = Depends(verify_user_id_match),
    db_session: Session = Depends(get_db_session)
) -> TaskSingleResponse:
    """
    Create a new task for the authenticated user.

    Args:
        user_id: The ID of the user creating the task
        task_request: The task data to create
        current_user: The currently authenticated user (from JWT)
        verified_user_id: Verified user ID that matches JWT (from dependency)
        db_session: Database session for operations

    Returns:
        TaskSingleResponse containing the created task
    """
    # Verify that the user_id in the path matches the authenticated user
    token_user_id = current_user.get("sub")
    if token_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot create tasks for another user"
        )

    # Create the task using the service layer
    created_task = TaskService.create_task(
        db_session=db_session,
        user_id=user_id,
        task_data=task_request
    )

    return TaskSingleResponse(
        success=True,
        data=created_task,
        message="Task created successfully"
    )


@router.put("/tasks/{task_id}", response_model=TaskSingleResponse)
def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdateRequest,
    current_user: dict = Depends(get_current_user),
    verified_user_id: str = Depends(verify_user_id_match),
    task: Task = Depends(verify_task_ownership),
    db_session: Session = Depends(get_db_session)
) -> TaskSingleResponse:
    """
    Update a specific task for the authenticated user.

    Args:
        user_id: The ID of the user updating the task
        task_id: The ID of the task to update
        task_update: The updated task data
        current_user: The currently authenticated user (from JWT)
        verified_user_id: Verified user ID that matches JWT (from dependency)
        task: The task object verified to belong to the user (from dependency)
        db_session: Database session for operations

    Returns:
        TaskSingleResponse containing the updated task
    """
    # Update the task using the service layer
    updated_task = TaskService.update_task(
        db_session=db_session,
        task_id=task_id,
        task_update=task_update
    )

    if updated_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify the task belongs to the user
    if updated_task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to update this task"
        )

    return TaskSingleResponse(
        success=True,
        data=updated_task,
        message=f"Task {task_id} updated successfully"
    )


@router.delete("/tasks/{task_id}")
def delete_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(get_current_user),
    verified_user_id: str = Depends(verify_user_id_match),
    task: Task = Depends(verify_task_ownership),
    db_session: Session = Depends(get_db_session)
) -> ApiResponse:
    """
    Delete a specific task for the authenticated user.

    Args:
        user_id: The ID of the user deleting the task
        task_id: The ID of the task to delete
        current_user: The currently authenticated user (from JWT)
        verified_user_id: Verified user ID that matches JWT (from dependency)
        task: The task object verified to belong to the user (from dependency)
        db_session: Database session for operations

    Returns:
        ApiResponse indicating success or failure
    """
    # Delete the task using the service layer
    deleted = TaskService.delete_task(
        db_session=db_session,
        task_id=task_id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return ApiResponse(
        success=True,
        message=f"Task {task_id} deleted successfully"
    )


@router.patch("/tasks/{task_id}/complete")
def toggle_task_completion(
    user_id: str,
    task_id: int,
    toggle_request: ToggleCompletionRequest,
    current_user: dict = Depends(get_current_user),
    verified_user_id: str = Depends(verify_user_id_match),
    task: Task = Depends(verify_task_ownership),
    db_session: Session = Depends(get_db_session)
) -> TaskSingleResponse:
    """
    Toggle the completion status of a specific task for the authenticated user.

    Args:
        user_id: The ID of the user toggling the task completion
        task_id: The ID of the task to update
        toggle_request: The request containing the completion status
        current_user: The currently authenticated user (from JWT)
        verified_user_id: Verified user ID that matches JWT (from dependency)
        task: The task object verified to belong to the user (from dependency)
        db_session: Database session for operations

    Returns:
        TaskSingleResponse containing the updated task
    """
    # Toggle the task completion using the service layer
    updated_task = TaskService.toggle_task_completion(
        db_session=db_session,
        task_id=task_id,
        completed=toggle_request.completed
    )

    if updated_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify the task belongs to the user
    if updated_task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to update this task"
        )

    return TaskSingleResponse(
        success=True,
        data=updated_task,
        message=f"Task {task_id} completion status updated successfully"
    )