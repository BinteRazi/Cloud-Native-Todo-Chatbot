from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ConversationBase(BaseModel):
    user_id: str

class ConversationCreate(ConversationBase):
    id: Optional[str] = None

class ConversationRead(ConversationBase):
    id: str
    created_at: datetime
    updated_at: datetime
    expires_at: datetime

    class Config:
        from_attributes = True

class MessageBase(BaseModel):
    conversation_id: str
    role: str
    content: str

class MessageCreate(MessageBase):
    pass

class MessageRead(MessageBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True