"""Настройки приложения."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Конфигурация из переменных окружения."""

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/mi"
    log_level: str = "INFO"

    class Config:
        """Pydantic config."""

        env_file = ".env"


settings = Settings()
