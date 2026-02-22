v# 07_backend_Appstorespy

Django + GraphQL (Graphene): регистрация, логин, логаут, загрузка файла, просмотр информации о файле (обработка — подсчёт строк).

## Постановка задачи

См. [TASK.md](./TASK.md).

## Команды в терминале (локально, без Docker)

По умолчанию используется **SQLite** — PostgreSQL не нужен.

```powershell
cd C:\Users\rifer\PycharmProjects\repo\07_backend_Appstorespy
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd backend
python manage.py migrate
python manage.py runserver
```

Откройте в браузере: **http://127.0.0.1:8000/graphql/**  
Подробно: **[КАК_ЗАПУСТИТЬ.md](../КАК_ЗАПУСТИТЬ.md)**.

## Локальный запуск

1. Окружение и зависимости (см. блок выше).
2. БД — SQLite по умолчанию.
3. `cd backend && python manage.py migrate && python manage.py runserver` → http://127.0.0.1:8000/graphql/

## Запуск в Docker

Из папки задания, при запущенном Docker Desktop:

```powershell
cd C:\Users\rifer\PycharmProjects\repo\07_backend_Appstorespy
docker compose up --build
```

GraphQL: http://localhost:8000/graphql/

## Примеры запросов (GraphQL)

- Регистрация: mutation { register(email: "...", password: "...") { user { id email } } }
- Логин: mutation { login(email: "...", password: "...") { token } }
- Загрузка: mutation (с файлом через multipart) uploadFile(file: ...) { file { id info } }
- Информация о файле: query { fileInfo(fileId: 1) { id info } }
