from loguru import logger
from core.exceptions import ExternalServiceError
from services.get_llm import get_embeddings

# for storing
def embed_document(text: str) -> list[float]:
    """Text we are SAVING -> 1536 numbers. Used in the save flow."""
    try:
        return get_embeddings().embed_documents([text], task_type="RETRIEVAL_DOCUMENT")[0]
    except Exception as e:
        logger.exception("Embedding (document) failed")  # cause goes to the log
        raise ExternalServiceError() from e


# for searching purpose
def embed_query(text: str) -> list[float]:
    """A question we are SEARCHING with -> 1536 numbers. Used in the ask flow later."""
    try:
        return get_embeddings().embed_query(text, task_type="RETRIEVAL_QUERY")
    except Exception as e:
        logger.exception("Embedding (query) failed")
        raise ExternalServiceError() from e