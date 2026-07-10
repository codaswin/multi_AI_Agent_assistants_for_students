# backend/app/models/chat.py
from typing import List, Optional
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    query: str = Field(..., description="The user's input question.")

class ChatResponse(BaseModel):
    source: str = Field(..., description="Indicates if the answer came from 'internal_knowledge' or 'internet_research'.")
    answer: str = Field(..., description="The final synthesized answer.")
    confidence: Optional[float] = Field(default=None, description="RAG confidence score if answered by Agent 1.")
    sources: Optional[List[str]] = Field(default=None, description="List of URLs if answered by Agent 2.")
    is_verified: Optional[bool] = Field(default=None, description="Whether the internet data was verified and logged.")