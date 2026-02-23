"""Application configuration from environment."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str | None = None
    CELERY_BROKER_URL: str = "redis://localhost:6379/0"

    MAX_FILE_SIZE_MB: float = 10.0
    RATE_LIMIT_GENERATE: int = 5
    RATE_LIMIT_SCAN: int = 10
    RATE_LIMIT_HEALTH: int = 100
    RATE_LIMIT_WINDOW_SECONDS: int = 60

    JOB_TTL_SECONDS: int = 600
    DEBUG: bool = False
    APP_VERSION: str = "1.0.0"


settings = Settings()
