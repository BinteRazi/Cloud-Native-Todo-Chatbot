from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class TaskRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    completed: bool = False


class TaskUpdateRequest(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    completed: Optional[bool] = None


class TaskResponse(BaseModel):
    id: int
    user_id: str
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime


class ApiResponse(BaseModel):
    success: bool
    data: Optional[dict] = None
    message: Optional[str] = None
    error: Optional[str] = None


class TaskListResponse(BaseModel):
    success: bool
    data: List[TaskResponse]
    message: Optional[str] = None
    error: Optional[str] = None


class TaskSingleResponse(BaseModel):
    success: bool
    data: Optional[TaskResponse] = None
    message: Optional[str] = None
    error: Optional[str] = None


class ToggleCompletionRequest(BaseModel):
    completed: bool