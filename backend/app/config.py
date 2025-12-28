from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List


class Settings(BaseSettings):
    # Application Settings
    APP_NAME: str = "Medical Note Formatter"
    APP_VERSION: str = "1.0.0"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    DEBUG: bool = False

    # Database Settings
    DATABASE_URL: str = "sqlite:///./medical_notes.db"
    # For PostgreSQL: "postgresql://user:password@localhost/dbname"

    # CORS Settings
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # LLM Provider API Keys
    ANTHROPIC_API_KEY: str = ""
    OPENAI_API_KEY: str = ""
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    # Default Models
    ANTHROPIC_DEFAULT_MODEL: str = "claude-sonnet-4-5-20250929"
    OPENAI_DEFAULT_MODEL: str = "gpt-4o"
    OLLAMA_DEFAULT_MODEL: str = "llama2"

    # Generation Settings
    MAX_TOKENS: int = 8000
    TEMPERATURE: float = 0.7

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # API Rate Limiting (future)
    RATE_LIMIT_PER_MINUTE: int = 60

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    return Settings()
