"""Контракт LLM-клиента и заглушка реализации.

Провайдер-нейтральный контракт: generate_analysis(type, period, data_snapshot) -> AIAnalysis.
Каждый AI-отчёт обязан хранить снимок исходных данных (data_snapshot),
на которых он построен, — для проверяемости цифр (FR-5.7).
"""

from typing import Any, Protocol, TypedDict

from app.config import Settings, get_settings


class AIAnalysis(TypedDict, total=False):
    """Структура AI-анализа (отчёта), возвращаемого LLM-клиентом."""

    type: str  # тип анализа (например, "weekly", "monthly")
    period: str  # анализируемый период (например, "2026-07-21..2026-07-27")
    summary: str  # текстовое резюме от LLM
    recommendations: list[str]  # рекомендации от LLM
    data_snapshot: dict[str, Any]  # снимок исходных данных, на которых построен отчёт


class LLMClient(Protocol):
    """Интерфейс LLM-провайдера (OpenAI-compatible и др.)."""

    def generate_analysis(
        self,
        analysis_type: str,
        period: str,
        data_snapshot: dict[str, Any],
    ) -> AIAnalysis:
        """Сформировать AI-анализ по снимку данных системы.

        Реализация обязана:
        - запрещать LLM придумывать факты (все цифры — только из data_snapshot);
        - логировать версию промпта, провайдера, модель, расход токенов и ошибки;
        - корректно обрабатывать таймауты и лимиты API.
        """
        ...


class StubLLMClient:
    """Заглушка LLM-клиента: провайдер ещё не подключён.

    Портал обязан полностью работать без LLM-функций (FR-5.11),
    поэтому заглушка безопасна для использования в MVP.
    """

    def __init__(self, settings: Settings | None = None) -> None:
        self._settings = settings or get_settings()

    def generate_analysis(
        self,
        analysis_type: str,
        period: str,
        data_snapshot: dict[str, Any],
    ) -> AIAnalysis:
        """Не реализовано: подключение OpenAI-compatible клиента — следующая итерация."""
        raise NotImplementedError(
            "LLM-провайдер ещё не подключён (реализация — следующая итерация)"
        )
