# backend/app/agents/tools/rag_tool.py
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
from app.rag.vector_store import FAISSManager

class RAGSearchInput(BaseModel):
    query: str = Field(..., description="The student's question to search in the knowledge base.")

class RAGSearchTool(BaseTool):
    name: str = "Knowledge Base Search"
    description: str = "Search the local knowledge base for official CAT Mentorship program information."
    args_schema: Type[BaseModel] = RAGSearchInput
    
    def _run(self, query: str) -> str:
        """
        Executes the similarity search and formats the output for the LLM.
        """
        faiss_manager = FAISSManager()
        results = faiss_manager.similarity_search(query, k=4)
        
        if not results:
            return "No relevant information found in the official knowledge base."
        
        formatted_results = []
        for doc, score in results:
            # We include the L2 distance score so the LLM knows how mathematically close the match is.
            # (Lower L2 distance means higher relevance).
            formatted_results.append(
                f"Content: {doc.page_content}\n"
                f"Source: {doc.metadata.get('source', 'Unknown')} (Distance: {score:.4f})"
            )
            
        return "\n\n---\n\n".join(formatted_results)