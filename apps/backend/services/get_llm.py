from langchain_google_genai import ChatGoogleGenerativeAI
from core.config import settings


def get_llm() -> ChatGoogleGenerativeAI:
    """Small, cheap model for intent and extraction."""
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite", 
        google_api_key=settings.google_api_key,
        temperature=0,   # same input gives the same answer
        timeout=30,      # don't hang forever
        max_retries=2,   # retry on temporary failures
    )