# Тестовое задание Market Intelligence (Avito) — Backend

Источник: [Hexlet/ru-test-assignments — Market Intelligence](https://github.com/Hexlet/ru-test-assignments/tree/main/backend/Python/MarketIntelligence)

## Описание

Сервис для отслеживания изменения количества объявлений по поисковому запросу и региону (например, Авито). JSON API без UI.

- **POST /add** — принять поисковую фразу и регион, зарегистрировать в системе, вернуть id пары.
- **GET /stat** — принять id и интервал, вернуть счётчики и временные метки.

Опрос для каждого id — 1 раз в час. Язык: Python 3.7/3.8, Docker/docker-compose, type hints, PEP. Хранение: PostgreSQL (или MongoDB). Для получения числа объявлений — парсинг страницы или анализ API.
