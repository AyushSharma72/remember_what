from pathlib import Path
from typing import Literal
from uuid import UUID

from pydantic_settings import BaseSettings, SettingsConfigDict

# apps/backend/.env, found from this file's location, not from the folder you start uvicorn in
ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


class Settings(BaseSettings):
    embedding_dim: int = 1536 
    database_url: str
    test_user_id: UUID
    google_api_key: str = ""
    environment: Literal["dev", "staging", "prod"] = "dev"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    cors_origins: list[str]
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


settings = Settings()

