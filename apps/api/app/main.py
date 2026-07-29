"""Точка входа FastAPI-приложения (app factory)."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import auth, health, users
from app.config import get_settings
from app.scheduler import create_scheduler

logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    """Собрать экземпляр FastAPI-приложения."""
    settings = get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        # Запускаем планировщик фоновых задач вместе с приложением
        scheduler = create_scheduler()
        scheduler.start()
        logger.info("Планировщик фоновых задач запущен")
        yield
        scheduler.shutdown(wait=False)

    app = FastAPI(title="Прогресс-трекер — API", lifespan=lifespan)

    # CORS: фронтенд (APP_URL) и локальная разработка
    allowed_origins = {
        settings.app_url,
        "http://localhost",
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:8000",
    }
    app.add_middleware(
        CORSMiddleware,
        allow_origins=sorted(allowed_origins),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router, prefix="/api/v1")
    app.include_router(auth.router, prefix="/api/v1")
    app.include_router(users.router, prefix="/api/v1")

    return app


app = create_app()
