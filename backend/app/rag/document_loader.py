# backend/app/rag/document_loader.py
import logging
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

logger = logging.getLogger(__name__)

class DocumentLoader:
    """
    Handles the ingestion of raw files into LangChain Document objects.
    """
    
    @staticmethod
    def load_pdf(file_path: str) -> List[Document]:
        """
        Loads a PDF file and extracts its text and metadata.
        """
        try:
            logger.info(f"Loading PDF document from: {file_path}")
            loader = PyPDFLoader(file_path)
            documents = loader.load()
            logger.info(f"Successfully loaded {len(documents)} pages from {file_path}")
            return documents
        except Exception as e:
            logger.error(f"Failed to load PDF {file_path}: {e}", exc_info=True)
            raise e