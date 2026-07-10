# backend/app/core/config.py
from typing import List, Union
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Core Application Settings
    PROJECT_NAME: str = "CAT Mentorship AI Support"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"

    # CORS Settings
    BACKEND_CORS_ORIGINS: Union[str, List[str]] = []

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",") if i.strip()]
        elif isinstance(v, list):
            return v
        return []

    # AI Integration Settings
    OPENAI_API_KEY: str
    OPENAI_MODEL_NAME: str = "gpt-4o"

    # RAG Settings
    FAISS_INDEX_PATH: str = "./rag/index"

    # Google Settings (Optional for early phases)
    GOOGLE_APPLICATION_CREDENTIALS: str | None = None

    # Load from .env file (extra="ignore" prevents crashes from system env vars)
    model_config = SettingsConfigDict(
        env_file=".env", 
        case_sensitive=True, 
        extra="ignore"
    )

# Instantiate the settings object to be used across the app
settings = Settings()