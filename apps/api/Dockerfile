FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    TZ=UTC

WORKDIR /app

# Сначала метаданные — для кеширования слоя с зависимостями
COPY pyproject.toml README.md ./
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./

RUN pip install --no-cache-dir .

# Каталог для SQLite-данных (DATABASE_URL=sqlite:////data/app.db)
RUN mkdir -p /data
VOLUME /data

EXPOSE 8000

# Применяем миграции и запускаем API
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
