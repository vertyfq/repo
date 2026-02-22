# 04_backend_MarketIntelligence

Сервис отслеживания количества объявлений по запросу и региону (тестовое Market Intelligence / Avito). FastAPI + PostgreSQL + фоновая задача раз в час.

## Постановка задачи

См. [TASK.md](./TASK.md).

## Команды в терминале (локально)

Нужен **PostgreSQL** (установите с postgresql.org, если Docker не используете).

```powershell
cd C:\Users\rifer\PycharmProjects\repo\04_backend_MarketIntelligence
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
set DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/mi
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Откройте в браузере: **http://localhost:8000** и **http://localhost:8000/docs**

Воркер (в отдельном терминале): `set DATABASE_URL=...` затем `python -m app.worker`. Подробно: **[КАК_ЗАПУСТИТЬ.md](../КАК_ЗАПУСТИТЬ.md)**.

## Локальный запуск

1. Создать виртуальное окружение и установить зависимости (см. блок выше).
2. Запустить PostgreSQL, задать `DATABASE_URL`.
3. Запустить приложение: `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`.
4. Воркер (опционально) в отдельном терминале: `python -m app.worker`.

## Запуск в Docker

Только из **этой папки** и при запущенном Docker Desktop:

```powershell
cd C:\Users\rifer\PycharmProjects\repo\04_backend_MarketIntelligence
docker compose up --build
```

API: http://localhost:8000. Документация: http://localhost:8000/docs.

## Структура

- `app/` — FastAPI приложение, модели, API, воркер.
- `alembic/` — миграции БД.
- `docker-compose.yml`, `Dockerfile`.
