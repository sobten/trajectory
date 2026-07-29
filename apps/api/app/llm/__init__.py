"""Провайдер-нейтральный LLM-модуль (интерфейс-заглушка).

Реализация OpenAI-compatible клиента — следующая итерация.
"""

from app.llm.base import AIAnalysis, LLMClient, StubLLMClient

__all__ = ["AIAnalysis", "LLMClient", "StubLLMClient"]
