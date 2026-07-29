"""Схемы запросов и ответов аутентификации."""

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """Данные регистрации первого пользователя (владельца портала)."""

    email: EmailStr
    name: str = Field(min_length=1, max_length=200)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    """Данные входа по email и паролю."""

    email: EmailStr
    password: str


class TokenPair(BaseModel):
    """Пара токенов: access + refresh."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshRequest(BaseModel):
    """Запрос новой пары токенов по refresh-токену."""

    refresh_token: str
