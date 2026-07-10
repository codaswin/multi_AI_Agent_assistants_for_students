# backend/app/api/v1/router.py
from fastapi import APIRouter
from app.api.v1.endpoints import health, chat

# Create the main v1 router
api_router = APIRouter()

# Include individual endpoint routers
api_router.include_router(health.router, prefix="/health", tags=["System"])
api_router.include_router(chat.router, prefix="/chat", tags=["AI Chat"])