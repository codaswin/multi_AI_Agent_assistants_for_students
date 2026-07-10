# backend/app/agents/tools/web_search_tool.py
import logging
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
from duckduckgo_search import DDGS

logger = logging.getLogger(__name__)

class WebSearchInput(BaseModel):
    query: str = Field(..., description="The specific search query to look up on the internet.")

class WebSearchTool(BaseTool):
    name: str = "Internet Search Tool"
    description: str = "Search the internet for up-to-date information, articles, and references."
    args_schema: Type[BaseModel] = WebSearchInput

    def _run(self, query: str) -> str:
        """
        Executes a web search using DuckDuckGo and formats the top 3 results.
        """
        logger.info(f"Agent executing web search for: '{query}'")
        try:
            with DDGS() as ddgs:
                # Limit to top 3 results to save token context limits for the LLM
                results = list(ddgs.text(query, max_results=3))
            
            if not results:
                return "No useful results found on the internet."
            
            formatted_results = []
            for res in results:
                formatted_results.append(
                    f"Title: {res.get('title')}\n"
                    f"Information: {res.get('body')}\n"
                    f"Source Link: {res.get('href')}"
                )
                
            return "\n\n---\n\n".join(formatted_results)
            
        except Exception as e:
            logger.error(f"Web search failed: {e}")
            return "An error occurred while searching the internet. Proceed with existing knowledge."