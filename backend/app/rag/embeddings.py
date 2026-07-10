# backend/app/rag/embeddings.py
import logging
from langchain_openai import OpenAIEmbeddings
from app.core.config import settings

logger = logging.getLogger(__name__)

def get_embedding_model() -> OpenAIEmbeddings:
    """
    Initializes and returns the OpenAI embeddings model.
    By centralizing this, we ensure the exact same model is used for both
    indexing documents and querying the vector store.
    """
    logger.debug("Initializing OpenAI Embeddings model (text-embedding-3-small).")
    return OpenAIEmbeddings(
        openai_api_key=settings.OPENAI_API_KEY,
        model="text-embedding-3-small"
    )