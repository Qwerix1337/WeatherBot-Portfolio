import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv

# Импортируем бизнес-логику
from weather_service import get_weather, get_weather_by_coords

load_dotenv()
logging.basicConfig(level=logging.INFO)

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


# --- Хелперы ---
async def send_weather_info(message: types.Message, data: dict):
    response_text = (
        f"🌍 <b>Погода в городе {data['city']}:</b>\n\n"
        f"🌡 <b>Температура:</b> {data['temp']}°C "
        f"(ощущается как {data['feels_like']}°C)\n"
        f"☁️ <b>Описание:</b> {data['desc'].capitalize()}\n"
        f"💧 <b>Влажность:</b> {data['humidity']}%\n"
        f"💨 <b>Ветер:</b> {data['wind']} м/с"
    )
    await message.reply(response_text, parse_mode="HTML", reply_markup=types.ReplyKeyboardRemove())


# --- Хендлеры ---

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = ReplyKeyboardBuilder()
    kb.button(text="📍 Отправить геолокацию", request_location=True)
    kb.adjust(1)

    await message.answer(
        "👋 <b>Привет! Я WeatherBot.</b>\n\n"
        "Напиши название города или нажми кнопку ниже, чтобы я нашел тебя сам.",
        parse_mode="HTML",
        reply_markup=kb.as_markup(resize_keyboard=True, one_time_keyboard=False)
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "🆘 <b>Как пользоваться ботом?</b>\n\n"
        "1. <b>Напиши название города</b> (например: <code>Paris</code>, <code>Kyiv</code>).\n"
        "2. <b>Нажми кнопку «📍 Отправить геолокацию»</b>, чтобы узнать погоду там, где ты сейчас.\n\n"
        "🛠 <i>Если бот молчит — проверь правильность написания города.</i>",
        parse_mode="HTML"
    )


@dp.message(F.location)
async def handle_location(message: types.Message):
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    lat = message.location.latitude
    lon = message.location.longitude
    try:
        weather_data = await get_weather_by_coords(lat, lon)
        if weather_data:
            await send_weather_info(message, weather_data)
        else:
            await message.reply("❌ Не удалось определить погоду.")
    except Exception as e:
        logging.error(f"Error: {e}")
        await message.reply("⚠️ Произошла ошибка сервиса.")


@dp.message(F.text)
async def handle_text_city(message: types.Message):
    city = message.text.strip()
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    try:
        weather_data = await get_weather(city)
        if weather_data:
            await send_weather_info(message, weather_data)
        else:
            await message.reply("❌ Не нашел такой город. Проверь название.")
    except Exception as e:
        logging.error(f"Error: {e}")
        await message.reply("⚠️ Произошла ошибка сервиса.")


async def main():
    print("Бот запущен...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")