# backend/app/services/crew_service.py
import json
import logging
from crewai import Crew
from pydantic import ValidationError

from app.agents.customer_support import get_support_agent, get_support_task
from app.agents.internet_researcher import get_research_agent, get_research_task
from app.agents.knowledge_updater import get_updater_agent, get_update_task
import app.memory  # This triggers the __init__.py to set up the storage directory

logger = logging.getLogger(__name__)

class MentorshipCrewService:
    """
    Orchestrates the execution flow between Agent 1, Agent 2, and Agent 3.
    """
    
    def __init__(self, google_doc_id: str = "19LfBCfeBeB4JpAsNIzIY9-acKpxN5kc6lP-pUJ2bbKE"):
        # In a full production environment, this ID would come from core/config.py
        self.google_doc_id = google_doc_id

    def process_query(self, query: str) -> dict:
        """
        Executes the AI workflow based on the student's query.
        """
        logger.info(f"--- Processing new query: '{query}' ---")
        
        # ==========================================
        # PHASE 1: Internal Knowledge Search (Agent 1)
        # ==========================================
        support_agent = get_support_agent()
        support_task = get_support_task(support_agent, query)
        
        support_crew = Crew(
            agents=[support_agent],
            tasks=[support_task],
            memory=True, # Enables Short-Term, Long-Term, and Entity Memory
            verbose=True
        )
        
        logger.info("Executing Agent 1: Customer Support...")
        support_result = support_crew.kickoff()
        
        try:
            # Parse the JSON string returned by the LLM
            support_data = json.loads(support_result.raw)
        except (json.JSONDecodeError, AttributeError) as e:
            logger.error(f"Failed to parse Agent 1 output as JSON: {e}")
            support_data = {
                "answer": str(support_result.raw), 
                "confidence": 0.0, 
                "needs_web_search": True
            }

        # If Agent 1 is confident, return the answer immediately and skip the rest.
        if not support_data.get("needs_web_search"):
            logger.info("Agent 1 successfully answered the query from the internal knowledge base.")
            return {
                "source": "internal_knowledge",
                "answer": support_data.get("answer"),
                "confidence": support_data.get("confidence")
            }

        # ==========================================
        # PHASE 2: Internet Research (Agent 2)
        # ==========================================
        logger.info("Agent 1 requested assistance. Executing Agent 2: Internet Research...")
        research_agent = get_research_agent()
        research_task = get_research_task(research_agent, query)
        
        research_crew = Crew(
            agents=[research_agent],
            tasks=[research_task],
            memory=True, # Allows Agent 2 to remember previous internet searches
            verbose=True
        )
        
        research_result = research_crew.kickoff()
        
        try:
            research_data = json.loads(research_result.raw)
        except (json.JSONDecodeError, AttributeError) as e:
            logger.error(f"Failed to parse Agent 2 output as JSON: {e}")
            research_data = {
                "answer": str(research_result.raw), 
                "sources": [], 
                "is_verified": False
            }

        # ==========================================
        # PHASE 3: Knowledge Base Update (Agent 3)
        # ==========================================
        # We only trigger the updater if the research is marked as verified.
        if research_data.get("is_verified"):
            logger.info("Verified internet data found. Executing Agent 3: Knowledge Updater...")
            updater_agent = get_updater_agent()
            update_task = get_update_task(
                agent=updater_agent, 
                query=query, 
                research_answer=research_data.get("answer"),
                sources=research_data.get("sources", []),
                document_id=self.google_doc_id
            )
            
            # Memory is False here because data entry tasks don't require historical context
            update_crew = Crew(
                agents=[updater_agent],
                tasks=[update_task],
                memory=False, 
                verbose=True
            )
            
            # We don't block returning the answer to the user while this runs
            # Note: In a true async FastAPI setup, this could be dispatched to a background task (Celery).
            update_crew.kickoff()
        else:
            logger.info("Internet data was unverified. Skipping Agent 3.")

        return {
            "source": "internet_research",
            "answer": research_data.get("answer"),
            "sources": research_data.get("sources", []),
            "is_verified": research_data.get("is_verified")
        }