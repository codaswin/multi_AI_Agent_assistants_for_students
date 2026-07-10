# backend/app/api/v1/endpoints/health.py
from fastapi import APIRouter, status
from app.models.responses import SuccessResponse

router = APIRouter()

@router.get(
    "/", 
    response_model=SuccessResponse[dict], 
    status_code=status.HTTP_200_OK,
    summary="System Health Check"
)
async def health_check():
    """
    Verify that the API is running and responsive.
    """
    return SuccessResponse(
        success=True,
        message="API is healthy and running",
        data={"status": "online"}
    )