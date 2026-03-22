"""Application configuration from environment variables."""
from pydantic import BaseSettings, AnyUrl


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    app_name: str = "Resume Analyzer"
    debug: bool = False
    database_url: AnyUrl

    class Config:
        """Load settings from .env file."""

        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
