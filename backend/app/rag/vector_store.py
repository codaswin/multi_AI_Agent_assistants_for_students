# backend/app/rag/vector_store.py
import os
import logging
from typing import List, Tuple
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.core.config import settings
from app.rag.embeddings import get_embedding_model

logger = logging.getLogger(__name__)

class FAISSManager:
    """
    Manages the FAISS vector database for storing and retrieving document embeddings.
    """
    
    def __init__(self):
        self.index_path = settings.FAISS_INDEX_PATH
        self.embeddings = get_embedding_model()
        self.vector_store = self._load_or_create_index()

    def _load_or_create_index(self) -> FAISS | None:
        """
        Attempts to load an existing FAISS index from disk. 
        Returns None if no index exists yet.
        """
        if os.path.exists(self.index_path) and os.listdir(self.index_path):
            try:
                logger.info(f"Loading existing FAISS index from {self.index_path}")
                # allow_dangerous_deserialization is required for local FAISS loads in newer LangChain versions.
                # It is safe here because we are the only ones generating and saving this file.
                return FAISS.load_local(
                    folder_path=self.index_path,
                    embeddings=self.embeddings,
                    allow_dangerous_deserialization=True
                )
            except Exception as e:
                logger.error(f"Failed to load FAISS index: {e}")
                return None
        else:
            logger.info("No existing FAISS index found. A new one will be created upon adding documents.")
            return None

    def add_documents(self, documents: List[Document]) -> None:
        """
        Adds new document chunks to the FAISS index and saves it to disk.
        Supports incremental indexing.
        """
        if not documents:
            logger.warning("No documents provided to add_documents.")
            return

        logger.info(f"Adding {len(documents)} document chunks to FAISS index...")
        if self.vector_store is None:
            # Create a brand new index
            self.vector_store = FAISS.from_documents(documents, self.embeddings)
        else:
            # Add to existing index
            self.vector_store.add_documents(documents)
            
        self._save_index()

    def _save_index(self) -> None:
        """
        Saves the current state of the FAISS index to disk.
        """
        if self.vector_store:
            logger.info(f"Saving FAISS index to {self.index_path}")
            os.makedirs(self.index_path, exist_ok=True)
            self.vector_store.save_local(self.index_path)

    def similarity_search(self, query: str, k: int = 4) -> List[Tuple[Document, float]]:
        """
        Searches the vector store for chunks similar to the query.
        Returns a list of tuples containing the Document and its distance score.
        Lower score = higher similarity (L2 distance).
        """
        if self.vector_store is None:
            logger.warning("Attempted to search, but FAISS index is empty.")
            return []
            
        logger.info(f"Executing similarity search for query: '{query}' (k={k})")
        # similarity_search_with_score returns L2 distance. 
        # Lower distance means higher confidence/similarity.
        results = self.vector_store.similarity_search_with_score(query, k=k)
        return results