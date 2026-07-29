# Study Progress Portal — Backend API

Backend портала трекинга прогресса обучения («Прогресс-трекер»).
Python 3.12 + FastAPI + SQLAlchemy 2.0 + Alembic. БД по умолчанию — SQLite,
переключение на PostgreSQL — через `DATABASE_URL` (`postgresql+psycopg://...`) без смены кода.

## Локальный запуск

```bash
cd apps/api
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Конфигурация (имена переменных — как в корневом .env.example)
cp ../../.env.example .env   # или задайте переменные окружения вручную
# Для локального запуска вне Docker удобно: DATABASE_URL=sqlite:///./dev.db

alembic upgrade head
uvicorn app.main:app --reload
```

API: `http://localhost:8000`, документация OpenAPI — `http://localhost:8000/docs`.

## Тесты

```bash
pytest
```

Тесты работают на отдельной тестовой SQLite БД (изоляция через dependency override).

## Миграции

```bash
alembic upgrade head                      # применить миграции
alembic revision --autogenerate -m "..."  # создать новую миграцию по моделям
```

## Docker

```bash
docker build -t study-portal-api .
docker run -p 8000:8000 -v study-portal-data:/data study-portal-api
```

Контейнер применяет миграции при старте; данные SQLite — в `/data`.
