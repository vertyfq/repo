# 08_backend_OstrovokTech

Django REST API: отели поставщиков, мета-отели, объединение и перепривязка, история привязок.

## Постановка задачи

См. [TASK.md](./TASK.md).

## Команды в терминале (локально, без Docker)

По умолчанию используется **SQLite** — PostgreSQL не нужен.

```powershell
cd C:\Users\rifer\PycharmProjects\repo\08_backend_OstrovokTech
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd api
python manage.py migrate
python manage.py runserver
```

Откройте в браузере: **http://127.0.0.1:8000/api/**  
Подробно: **[КАК_ЗАПУСТИТЬ.md](../КАК_ЗАПУСТИТЬ.md)**.

## Локальный запуск

1. Окружение и зависимости (см. блок выше).
2. БД — SQLite по умолчанию.
3. `cd api && python manage.py migrate && python manage.py runserver` → http://127.0.0.1:8000/api/

## Запуск в Docker

Из папки задания, при запущенном Docker Desktop:

```powershell
cd C:\Users\rifer\PycharmProjects\repo\08_backend_OstrovokTech
docker compose up --build
```

API: http://localhost:8000/api/

## Эндпоинты

- POST /api/hotels/ — создать отель поставщика (name, supplier_id)
- POST /api/meta-hotels/merge/ — создать мета-отель и привязать отели (hotel_ids: [1,2,3])
- GET /api/meta-hotels/ — список мета-отелей с вложенными отелями
- PATCH /api/hotels/{id}/ — перепривязать отель (meta_hotel_id)
- GET /api/hotels/{id}/history/ — история привязок отеля
