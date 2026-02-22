# 05_backend_KazanExpress

Django-админка для управления магазинами, товарами и категориями с мультиролями (KazanExpress test task).

## Постановка задачи

См. [TASK.md](./TASK.md).

## Команды в терминале (локально, без Docker)

```powershell
cd C:\Users\rifer\PycharmProjects\repo\05_backend_KazanExpress
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd store
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Откройте в браузере: **http://127.0.0.1:8000/admin/** (логин/пароль — из createsuperuser). Подробно: **[КАК_ЗАПУСТИТЬ.md](../КАК_ЗАПУСТИТЬ.md)**.

## Локальный запуск

1. Виртуальное окружение и зависимости (см. блок выше).
2. БД по умолчанию — SQLite, миграции: `cd store && python manage.py migrate`.
3. Суперпользователь: `python manage.py createsuperuser`.
4. Сервер: `python manage.py runserver` → http://127.0.0.1:8000/admin/

## Запуск в Docker

Команды выполнять **из папки 05_backend_KazanExpress** (здесь лежит docker-compose.yml), Docker Desktop должен быть запущен:

```powershell
cd C:\Users\rifer\PycharmProjects\repo\05_backend_KazanExpress
docker compose up --build
```

Админка: http://localhost:8000/admin/

После первого запуска создайте суперпользователя:
```powershell
docker compose exec web python manage.py createsuperuser
```

Если появляется ошибка «relation "catalog_shop" does not exist» — таблицы не созданы. Выполните миграции и перезапустите:
```powershell
docker compose exec web python manage.py migrate
```
Данные PostgreSQL теперь сохраняются между перезапусками (volume `postgres_data`).

## Роли

- **Product moderators** — права на модель Product (просмотр, изменение).
- **Full moderators** — права на Shop, Product, Category (просмотр, изменение).

Роли создаются через группы в админке (Группы) и привязку прав к моделям.
