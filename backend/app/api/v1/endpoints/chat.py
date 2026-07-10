# backend/app/api/v1/endpoints/chat.py
import logging
from fastapi import APIRouter, HTTPException, status
from app.models.responses import SuccessResponse
from app.models.chat import ChatRequest, ChatResponse
from app.services.crew_service import MentorshipCrewService

logger = logging.getLogger(__name__)
router = APIRouter()

# Instantiate the service once to keep memory context active if applicable
crew_service = MentorshipCrewService()

@router.post(
    "/", 
    response_model=SuccessResponse[ChatResponse],
    status_code=status.HTTP_200_OK,
    summary="Process a student query via CrewAI agents"
)
def process_chat_query(request: ChatRequest):
    """
    Receives a user query, routes it through the 3-Agent CrewAI pipeline,
    and returns the best possible answer.
    """
    try:
        logger.info(f"Received chat request: {request.query}")
        
        # CrewAI execution is synchronous and CPU-heavy.
        # In a massive scale production app, we would offload this to Celery/Redis.
        # For this setup, direct execution is acceptable.
        result = crew_service.process_query(request.query)
        
        response_data = ChatResponse(**result)
        
        return SuccessResponse(
            success=True,
            message="Query processed successfully",
            data=response_data
        )
        
    except Exception as e:
        logger.error(f"Error processing chat query: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while the AI agents were processing your request."
        )