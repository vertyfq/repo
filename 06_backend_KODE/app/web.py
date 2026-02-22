"""Flask API: GET /weather?city=..."""
from flask import Flask, jsonify, request

from app.weather import get_weather

app = Flask(__name__)


@app.route("/weather", methods=["GET"])
def weather():
    """
    GET /weather?city=<name> — температура (°C), давление (мм рт.ст.), ветер (м/с).
    Кеш 30 минут.
    """
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "missing city"}), 400
    result = get_weather(city)
    if result is None:
        return jsonify({"error": "weather unavailable or invalid city"}), 502
    return jsonify(result)
