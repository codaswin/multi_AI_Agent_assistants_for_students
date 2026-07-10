# backend/app/core/exceptions.py
import logging
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.models.responses import ErrorResponse

logger = logging.getLogger(__name__)

async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Catches any unhandled exceptions to prevent server crashes and return a clean JSON response.
    """
    logger.error(f"Unhandled Exception: {exc}", exc_info=True)
    response_content = ErrorResponse(
        success=False,
        error_code="INTERNAL_SERVER_ERROR",
        message="An unexpected error occurred on the server."
    ).model_dump()
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=response_content
    )

async def http_exception_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """
    Handles standard HTTP exceptions raised manually within the app.
    """
    logger.warning(f"HTTP Exception {exc.status_code}: {exc.detail}")
    response_content = ErrorResponse(
        success=False,
        error_code=f"HTTP_{exc.status_code}",
        message=str(exc.detail)
    ).model_dump()
    
    return JSONResponse(
        status_code=exc.status_code,
        content=response_content
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """
    Handles Pydantic validation errors when a user submits bad data.
    """
    logger.warning(f"Validation Error: {exc.errors()}")
    response_content = ErrorResponse(
        success=False,
        error_code="VALIDATION_ERROR",
        message="The data provided is invalid.",
        details=exc.errors()
    ).model_dump()
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=response_content
    )