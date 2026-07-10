# backend/scripts/ingest_data.py
import os
import sys
import logging

# Add the 'app' directory to the system path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.core.config import settings
from app.rag.document_loader import DocumentLoader
from app.rag.chunker import TextChunker
from app.rag.vector_store import FAISSManager

# Configure basic logging for the script
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), '../data')

def main():
    logger.info("--- Starting Knowledge Base Ingestion ---")
    
    if not os.path.exists(DATA_DIR):
        logger.error(f"Data directory not found at {DATA_DIR}. Creating it now.")
        os.makedirs(DATA_DIR, exist_ok=True)
        logger.info("Please place your PDF files in the 'backend/data' folder and run this script again.")
        return

    pdf_files = [f for f in os.listdir(DATA_DIR) if f.endswith('.pdf')]
    
    if not pdf_files:
        logger.warning(f"No PDF files found in {DATA_DIR}. Please add some PDFs to ingest.")
        return

    logger.info(f"Found {len(pdf_files)} PDF(s) to process.")

    # Initialize our RAG pipeline components
    chunker = TextChunker(chunk_size=1000, chunk_overlap=200)
    faiss_manager = FAISSManager()

    total_chunks = 0

    for filename in pdf_files:
        file_path = os.path.join(DATA_DIR, filename)
        logger.info(f"Processing: {filename}")
        
        try:
            # 1. Load Document
            documents = DocumentLoader.load_pdf(file_path)
            
            # 2. Split into Chunks
            chunks = chunker.split_documents(documents)
            total_chunks += len(chunks)
            
            # 3. Add to FAISS Vector Store
            faiss_manager.add_documents(chunks)
            
            logger.info(f"Successfully ingested {filename} ({len(chunks)} chunks).")
            
        except Exception as e:
            logger.error(f"Failed to process {filename}: {e}", exc_info=True)

    logger.info(f"--- Ingestion Complete! Added a total of {total_chunks} chunks to the Vector Database. ---")

if __name__ == "__main__":
    main()