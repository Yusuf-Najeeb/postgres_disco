# modules/chat/router.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from api.dependencies import DBSession
from modules.chat.schema import MessageCreate, ConversationCreate, ConversationResponse, MessageResponse
from modules.chat import service

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/conversations/", response_model=ConversationResponse, status_code=201)
async def create_conversation(data: ConversationCreate, db: Session = DBSession):
    return service.create_conversation(db, data)

@router.post("/conversations/{conversation_id}/messages/", response_model=MessageResponse, status_code=201)
async def send_message(conversation_id: int, data: MessageCreate, db: Session = DBSession):
    return service.send_message(db, conversation_id, data)

@router.get("/conversations/{conversation_id}/", response_model=ConversationResponse)
async def get_conversation(conversation_id: int, db: Session = DBSession):
    return service.get_conversation(db, conversation_id)