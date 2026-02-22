# 06_backend_KODE

Weather API: GET /weather?city=... — температура (°C), давление (мм рт.ст.), скорость ветра (м/с). Кеш 30 минут в PostgreSQL.

## Постановка задачи

См. [TASK.md](./TASK.md).

## Команды в терминале (локально, без Docker)

```powershell
cd C:\Users\rifer\PycharmProjects\repo\06_backend_KODE
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
set OPENWEATHER_API_KEY=ваш_ключ_с_openweathermap.org
python run.py
```

Откройте в браузере: **http://127.0.0.1:5000/weather?city=London**  
Без ключа погода с API не придёт; кеш по умолчанию — SQLite. Подробно: **[КАК_ЗАПУСТИТЬ.md](../КАК_ЗАПУСТИТЬ.md)**.

## Локальный запуск

1. Зависимости: `pip install -r requirements.txt`
2. Ключ: `set OPENWEATHER_API_KEY=...` (получить на https://openweathermap.org/api)
3. Запуск: `python run.py` → http://127.0.0.1:5000/weather?city=London

## Запуск в Docker

Из папки задания, при запущенном Docker Desktop:

```powershell
cd C:\Users\rifer\PycharmProjects\repo\06_backend_KODE
docker compose up --build
```

Укажите `OPENWEATHER_API_KEY` в .env или в docker-compose. API: http://localhost:5000/weather?city=London
