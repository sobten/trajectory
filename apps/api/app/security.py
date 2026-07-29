"""Безопасность: хеширование паролей (argon2) и JWT-токены (access + refresh)."""

from datetime import UTC, datetime, timedelta

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import Argon2Error

from app.config import get_settings

ALGORITHM = "HS256"

_password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """Захешировать пароль алгоритмом argon2."""
    return _password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    """Проверить пароль против argon2-хеша."""
    try:
        return _password_hasher.verify(password_hash, password)
    except Argon2Error:
        return False


def _create_token(subject: int, token_type: str, expires_delta: timedelta) -> str:
    """Сформировать подписанный JWT с полями sub, type, iat, exp."""
    now = datetime.now(UTC)
    payload = {
        "sub": str(subject),
        "type": token_type,
        "iat": now,
        "exp": now + expires_delta,
    }
    return jwt.encode(payload, get_settings().jwt_secret, algorithm=ALGORITHM)


def create_access_token(user_id: int) -> str:
    """Выдать access-токен для пользователя."""
    minutes = get_settings().jwt_access_token_expires_minutes
    return _create_token(user_id, "access", timedelta(minutes=minutes))


def create_refresh_token(user_id: int) -> str:
    """Выдать refresh-токен для пользователя."""
    days = get_settings().jwt_refresh_token_expires_days
    return _create_token(user_id, "refresh", timedelta(days=days))


def decode_token(token: str) -> dict:
    """Декодировать и проверить JWT. При ошибке выбрасывает jwt.PyJWTError."""
    return jwt.decode(token, get_settings().jwt_secret, algorithms=[ALGORITHM])
