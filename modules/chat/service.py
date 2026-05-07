from sqlalchemy.orm import Session
from fastapi import HTTPException
from openai import OpenAI

from modules.chat.model import Conversation, Message
from modules.chat.schema import MessageCreate, ConversationCreate
from config import settings, logger

client = OpenAI(base_url=settings.base_url, api_key=settings.openrouter_api_key)

def create_conversation(db: Session, data: ConversationCreate) -> Conversation:
    conversation = Conversation(title=data.title, user_id=data.user_id)
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    logger.info(f"New conversation created: {conversation.id}")
    return conversation

def get_conversation(db: Session, conversation_id: int) -> Conversation:
    conversation = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation

def send_message(db: Session, conversation_id: int, data: MessageCreate) -> Message:
    # 1. Verify conversation exists
    conversation = get_conversation(db, conversation_id)

    # 2. Save user message
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=data.content,
    )
    db.add(user_message)
    db.commit()

    # 3. Build full history to send to OpenAI
    history = [
        {"role": msg.role, "content": msg.content}
        for msg in conversation.messages
    ]

    # 4. Call OpenAI
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=history,
        )
        reply_content = response.choices[0].message.content
    except Exception as e:
        logger.error(f"failed to connect to OpenAI: {e}", exc_info=True)
        raise HTTPException(status_code=502, detail="Chat service unavailable")

    # 5. Save AI reply
    ai_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=reply_content,
    )
    db.add(ai_message)
    db.commit()
    db.refresh(ai_message)
    logger.info(f"Message exchange complete for conversation: {conversation.id}")
    return ai_message