# Тестовое задание KODE — Backend (Задача №2)

Источник: [Hexlet/ru-test-assignments — KODE](https://github.com/Hexlet/ru-test-assignments/tree/main/backend/Python/KODE)

## Описание

Реализовать API: **GET /weather?city=&lt;city_name&gt;** (название города на английском) возвращает:
- текущую температуру в градусах Цельсия;
- атмосферное давление (мм рт.ст.);
- скорость ветра (м/с).

При первом запросе данные берутся с openweathermap.org; при повторных запросах для того же города в течение 30 минут — из кеша (без запроса к API).

Код на GitHub, requirements.txt, инструкция по запуску.
