"""Фоновые задачи (APScheduler).

Сейчас — только placeholder-job; автогенерация отчётов и напоминания —
следующие итерации.
"""

import logging

from apscheduler.schedulers.background import BackgroundScheduler

logger = logging.getLogger(__name__)


def _tick() -> None:
    """Placeholder-задача: проверка, что планировщик жив."""
    logger.info("scheduler tick")


def create_scheduler() -> BackgroundScheduler:
    """Создать планировщик фоновых задач (ещё не запущенный)."""
    scheduler = BackgroundScheduler(timezone="UTC")
    scheduler.add_job(_tick, "interval", minutes=1, id="tick", replace_existing=True)
    return scheduler
