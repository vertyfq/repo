# 03_analytics_RealwebCamp

Тестовое задание Realweb Camp: математическая задача и анализ датасета интернет-компании (каналы, доход, средний чек, CR, прогноз).

## Постановка задачи

См. [TASK.md](./TASK.md).

## Команды в терминале (локально, без Docker)

```powershell
cd C:\Users\rifer\PycharmProjects\repo\03_analytics_RealwebCamp
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python analysis.py
```

Результаты появятся в консоли. **Localhost не нужен** — веб-сервера нет. Датасет: скачайте `Realweb summer_camp_data.csv` из [репозитория задания](https://github.com/Hexlet/ru-test-assignments/tree/main/analytics/Realweb%20Camp%20Analytics) и положите в эту папку. Полный список команд по всем заданиям: **[КАК_ЗАПУСТИТЬ.md](../КАК_ЗАПУСТИТЬ.md)**.

## Локальный запуск

1. Скачайте датасет `Realweb summer_camp_data.csv` и положите в папку `03_analytics_RealwebCamp` или укажите путь в скрипте.
2. Установите зависимости: `pip install -r requirements.txt`.
3. Запустите анализ: `python analysis.py`.

## Запуск в Docker (опционально)

Если Docker Desktop запущен:
```powershell
docker run --rm -v "%cd%:/work" -w /work python:3.11-slim bash -c "pip install pandas scipy && python analysis.py"
```
(предварительно скопируйте датасет в контейнер или смонтируйте папку с данными.)

## Структура

- `analysis.py` — код загрузки данных, расчётов и ответов на пункты a–e.
- `solution_math.md` — решение математической задачи (сколько чисел у Васи).
