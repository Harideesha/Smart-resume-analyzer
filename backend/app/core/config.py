"""Application configuration loaded from environment variables."""

from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field

ENV_FILE = Path(__file__).resolve().parent.parent.parent / ".env"


class Settings(BaseSettings):
    """Central configuration — all secrets come from env vars, never hardcoded."""

    # Groq
    GROQ_API_KEY: str = Field(..., description="Groq API key")
    GROQ_MODEL: str = Field(default="llama-3.3-70b-versatile")

    # App
    APP_ENV: str = Field(default="development")
    APP_PORT: int = Field(default=8000)
    APP_HOST: str = Field(default="0.0.0.0")
    LOG_LEVEL: str = Field(default="INFO")

    # CORS
    CORS_ORIGINS: str = Field(default="http://localhost:3001,http://localhost:5173")

    # Limits
    MAX_FILE_SIZE_MB: int = Field(default=5)
    MAX_REQUESTS_PER_MINUTE: int = Field(default=30)
    MAX_INPUT_TOKENS: int = Field(default=4096)
    MAX_OUTPUT_TOKENS: int = Field(default=2048)

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]

    @property
    def max_file_size_bytes(self) -> int:
        return self.MAX_FILE_SIZE_MB * 1024 * 1024

    model_config = {"env_file": str(ENV_FILE), "env_file_encoding": "utf-8"}


settings = Settings()
