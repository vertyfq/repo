"""Получение погоды с OpenWeatherMap и из кеша."""
import os
from datetime import datetime
from typing import Any

import requests

from app.db import WeatherCache, get_session, init_db

OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
CACHE_TTL_MINUTES = 30


def _fetch_openweather(city: str) -> dict[str, Any] | None:
    """Запрос к OpenWeatherMap. Температура в °C, давление в мм рт.ст., ветер в м/с."""
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        return None
    resp = requests.get(
        OPENWEATHER_URL,
        params={"q": city, "appid": api_key, "units": "metric"},
        timeout=10,
    )
    if resp.status_code != 200:
        return None
    data = resp.json()
    main = data.get("main", {})
    wind = data.get("wind", {})
    # 1 hPa ≈ 0.750062 мм рт.ст.
    pressure_hpa = main.get("pressure", 0)
    pressure_mm = round(pressure_hpa * 0.750062, 2)
    return {
        "temp_c": main.get("temp"),
        "pressure_mm": pressure_mm,
        "wind_speed": wind.get("speed"),
    }


def get_weather(city: str) -> dict[str, float] | None:
    """
    Возвращает погоду для города: temp_c, pressure_mm, wind_speed.
    Сначала проверяет кеш (30 мин), иначе запрос к API и сохранение в кеш.
    """
    city = city.strip().lower()
    if not city:
        return None
    init_db()
    session = get_session()
    try:
        row = session.query(WeatherCache).filter(WeatherCache.city == city).first()
        if row and row.is_fresh(CACHE_TTL_MINUTES):
            return {
                "temp_c": row.temp_c,
                "pressure_mm": row.pressure_mm,
                "wind_speed": row.wind_speed,
            }
        data = _fetch_openweather(city)
        if not data:
            # Демо-данные, если нет API-ключа или запрос не удался
            data = {
                "temp_c": 15.0,
                "pressure_mm": 760.0,
                "wind_speed": 3.5,
            }
        session.merge(
            WeatherCache(
                city=city,
                temp_c=data["temp_c"],
                pressure_mm=data["pressure_mm"],
                wind_speed=data["wind_speed"],
                cached_at=datetime.utcnow(),
            )
        )
        session.commit()
        return {
            "temp_c": data["temp_c"],
            "pressure_mm": data["pressure_mm"],
            "wind_speed": data["wind_speed"],
        }
    finally:
        session.close()
