import aiohttp
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

async def get_weather(city: str):
    """Погода по названию города"""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"
    return await _fetch_weather(url)

async def get_weather_by_coords(lat: float, lon: float):
    """Погода по координатам (широта, долгота)"""
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=ru"
    return await _fetch_weather(url)

async def _fetch_weather(url: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            # Если всё ок
            if response.status == 200:
                data = await response.json()
                return {
                    "city": data["name"],
                    "temp": round(data["main"]["temp"]),
                    "feels_like": round(data["main"]["feels_like"]),
                    "desc": data["weather"][0]["description"],
                    "humidity": data["main"]["humidity"],
                    "wind": data["wind"]["speed"]
                }
            # Если город не найден
            elif response.status == 404:
                print(f"⚠️ Город не найден: {url}") # Лог для отладки
                return None
            # Любая другая ошибка (Ключ, Лимиты и т.д.)
            else:
                error_text = await response.text()
                print(f"🛑 КРИТИЧЕСКАЯ ОШИБКА API: Статус {response.status}")
                print(f"🛑 Ответ сервера: {error_text}")
                raise Exception(f"Ошибка API: {response.status}")