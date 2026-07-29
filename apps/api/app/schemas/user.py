"""Схемы ответов о пользователе."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr

from app.models.user import UserRole


class UserOut(BaseModel):
    """Публичное представление пользователя (без хеша пароля)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    name: str
    role: UserRole
    timezone: str
    is_active: bool
    created_at: datetime
