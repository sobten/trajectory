# Прогресс-трекер — frontend (apps/web)

React 18 + TypeScript + Vite, Tailwind CSS, TanStack Query, React Router v6.

## Запуск

```bash
npm install
npm run dev      # dev-сервер (http://localhost:5173), /api проксируется на :8000
npm run build    # type-check (tsc) + production-сборка в dist/
npm run preview  # предпросмотр собранной версии
```

Backend (FastAPI) должен быть доступен по адресу из `VITE_API_URL`
(по умолчанию `http://localhost:8000`, см. `.env.example`).

## Docker

```bash
docker build -t study-progress-web .
```

Nginx раздаёт статику, делает SPA-fallback на `index.html` и проксирует
`/api/` на сервис `api:8000` (имя сервиса в docker-compose).
