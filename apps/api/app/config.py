"""Конфигурация приложения через pydantic-settings.

Имена переменных совпадают с корневым .env.example.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения; значения читаются из окружения и файла .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # в .env могут быть переменные других сервисов (VITE_* и т.п.)
    )

    # Общие
    app_env: str = "development"
    app_url: str = "http://localhost"
    tz: str = "UTC"

    # База данных: SQLite по умолчанию, PostgreSQL — postgresql+psycopg://...
    database_url: str = "sqlite:////data/app.db"

    # Аутентификация (JWT)
    jwt_secret: str = "change_me"
    jwt_access_token_expires_minutes: int = 60
    jwt_refresh_token_expires_days: int = 30

    # LLM-провайдер (OpenAI-compatible). Реализация клиента — следующая итерация.
    llm_base_url: str = "https://llm-provider.example/v1"
    llm_api_key: str = ""
    llm_model: str = ""
    llm_timeout_seconds: int = 30

    # Почта (напоминания)
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = ""


@lru_cache
def get_settings() -> Settings:
    """Вернуть кешированный экземпляр настроек."""
    return Settings()
