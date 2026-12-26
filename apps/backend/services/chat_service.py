from sqlalchemy.orm import Session
from core.config import settings
from models import Message
from schemas.chat import ChatResponse
from services.intent_service import detect_intent
from loguru import logger
from services.extraction_service import extract
from services.embeddings_service import embed_document;

FALLBACK_REPLY = (
    "Sorry, I wasn't able to understand that. "
    "If you want to save something into my memory, or ask about something you saved, just tell me."
)


def handle_message(db: Session, text: str) -> ChatResponse:
    user_id = settings.test_user_id

    # 1. Save the user's message
    db.add(Message(user_id=user_id, role="user", content=text))
    db.commit()
    # detect what is the intent of the user
    intent  = detect_intent(text).intent 
    logger.info("intent={}", intent) 

    if intent == 'save':
        # extract the user text meaning 
        extracted_data =  extract(text)
        # create embeddings
        embedded_doc = embed_document(extracted_data.summary)

        reply = f"I would save: {extracted_data} {embedded_doc}"       
    elif intent == 'ask':
        reply = f"(stub) I would search for: {text}"  
    else:
        reply = FALLBACK_REPLY

    # 2. Save the assistant's reply (separate commit so created_at differs)
    db.add(Message(user_id=user_id, role="assistant",content=reply))
    db.commit()

    return ChatResponse(reply=reply)