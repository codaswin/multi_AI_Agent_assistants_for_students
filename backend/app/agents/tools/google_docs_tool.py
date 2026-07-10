# backend/app/agents/tools/google_docs_tool.py
import logging
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
from app.services.google_docs import GoogleDocsService

logger = logging.getLogger(__name__)

class GoogleDocsInput(BaseModel):
    document_id: str = Field(..., description="The ID of the Google Document (found in the URL).")
    content: str = Field(..., description="The structured content (Question, Answer, Sources, Date) to append.")

class GoogleDocsAppendTool(BaseTool):
    name: str = "Google Docs Updater"
    description: str = "Appends newly discovered, verified information into the organization's Google Document."
    args_schema: Type[BaseModel] = GoogleDocsInput

    def _run(self, document_id: str, content: str) -> str:
        """
        Triggers the Google Docs Service to append text.
        """
        logger.info(f"Agent attempting to update Google Doc: {document_id}")
        docs_service = GoogleDocsService()
        
        success = docs_service.append_text(document_id=document_id, content=content)
        
        if success:
            return "Successfully appended the new knowledge to the Google Document."
        else:
            return "Failed to append to Google Document. Check API credentials and permissions."