"""Роутеры API версии 1."""

from app.api.v1 import auth, health, users

__all__ = ["auth", "health", "users"]
