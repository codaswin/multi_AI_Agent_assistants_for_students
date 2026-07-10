# backend/app/models/responses.py
from typing import Any, Generic, TypeVar, Optional
from pydantic import BaseModel, Field

# Define a generic type variable
T = TypeVar("T")

class SuccessResponse(BaseModel, Generic[T]):
    """
    Standard format for all successful API responses.
    """
    success: bool = Field(default=True, description="Indicates if the request was successful")
    message: str = Field(default="Request successful", description="A human-readable message")
    data: Optional[T] = Field(default=None, description="The actual payload of the response")

class ErrorResponse(BaseModel):
    """
    Standard format for all error API responses.
    """
    success: bool = Field(default=False, description="Indicates if the request failed")
    error_code: str = Field(default="INTERNAL_ERROR", description="A machine-readable error code")
    message: str = Field(default="An error occurred", description="A human-readable error message")
    details: Optional[Any] = Field(default=None, description="Additional context or validation errors")