from pydantic import BaseModel
from datetime import datetime

class MessageCreate(BaseModel):
    content: str

class MessageResponse(BaseModel):
    id: int
    content: str
    role: str
    created_at: datetime

    model_config = {"from_attributes": True}

class ConversationCreate(BaseModel):
    title: str
    user_id: int

class ConversationResponse(BaseModel):
    id: int
    title: str
    created_at: datetime
    messages: list[MessageResponse] = []

    model_config = {"from_attributes": True}