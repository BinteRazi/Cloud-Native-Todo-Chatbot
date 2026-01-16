from sqlmodel import Session, create_engine
from fastapi import HTTPException, status, Depends, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Generator, Optional
import os
from models import engine, Task
from utils import verify_token, get_user_id_from_token
from schemas import TaskResponse

# Security scheme for API docs
security = HTTPBearer()

# JWT Configuration
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET", "Ww6PcsGt3Buexo5yLHwKfdP2IOWANFvi")
ALGORITHM = "HS256"


def get_db_session() -> Generator[Session, None, None]:
    """Create and yield database session."""
    with Session(engine) as session:
        yield session


def get_current_user(token: HTTPAuthorizationCredentials = Security(security)) -> dict:
    """
    Extract and verify the current user from JWT token.

    Args:
        token: HTTP authorization credentials from request header

    Returns:
        Dictionary containing user information from token payload

    Raises:
        HTTPException: 401 if token is invalid, expired, or missing user info
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = verify_token(token.credentials)

        if payload is None:
            raise credentials_exception

        user_id: str = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        return payload

    except Exception:
        raise credentials_exception


def verify_task_ownership(task_id: int, current_user: dict = Depends(get_current_user), db_session: Session = Depends(get_db_session)) -> Task:
    """
    Verify that the authenticated user owns the specified task.

    Args:
        task_id: ID of the task to verify ownership for
        current_user: Current authenticated user (from JWT)
        db_session: Database session for querying

    Returns:
        Task object if ownership is verified

    Raises:
        HTTPException: 403 if user doesn't own the task, 404 if task doesn't exist
    """
    # Query the task from the database
    task = db_session.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Get user ID from current user's token
    token_user_id = current_user.get("sub")

    # Check if the task belongs to the current user
    if task.user_id != token_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Insufficient permissions to access this task"
        )

    return task


def verify_user_id_match(current_user: dict = Depends(get_current_user), user_id: str = None) -> str:
    """
    Verify that the user_id in the JWT matches the user_id in the path parameter.

    Args:
        current_user: Current authenticated user (from JWT)
        user_id: User ID from path parameter

    Returns:
        User ID if match is verified

    Raises:
        HTTPException: 403 if user IDs don't match
    """
    token_user_id = current_user.get("sub")

    if token_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: User ID in token does not match URL parameter"
        )

    return user_id