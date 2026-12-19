from core.config import settings
from services.get_llm import get_llm
from typing import Literal
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from core.exceptions import ExternalServiceError
from loguru import logger

class Intent(BaseModel):
    intent: Literal["save", "ask", "other"]  # the model must answer with one of these

PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You classify a message sent to a personal memory app. "
     "Answer 'save' if the user is telling you something to remember "
     "(a note, an event, a bill, a service, a phone number). "
     "Answer 'ask' if the user is asking a question about something they saved earlier. "
     "Answer 'other' for greetings or anything else."),
    ("human", "{text}"),
])

llm = get_llm()

def detect_intent(text: str) -> Intent:
    chain = PROMPT | llm.with_structured_output(Intent)

    try:
        return chain.invoke({"text": text})
    except Exception as e:
        logger.exception("Intent detection failed") 
        raise ExternalServiceError() from e   
     
