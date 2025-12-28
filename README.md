<div align="center">
  <img src="assets/cover.jpg" alt="Weather Bot Cover" width="100%">
  
  <h1>🌦 Weather Robot | Telegram Bot</h1>
  
  <p>
    <a href="https://t.me/WeatherTest_Robot">
      <img src="https://img.shields.io/badge/Telegram-Start_Bot-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Start Bot">
    </a>
    <img src="https://img.shields.io/badge/Python-3.11+-yellow?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
    <img src="https://img.shields.io/badge/Aiogram-3.x-blue?style=for-the-badge&logo=telegram&logoColor=white" alt="Aiogram Version">
  </p>

  <p>
    <b>Современный асинхронный бот для получения прогноза погоды.</b><br>
    <i>Учебный проект для портфолио (MVP).</i>
  </p>
</div>

---

## 📋 О проекте

**Weather Robot** — это демонстрация навыков разработки на Python с использованием асинхронных библиотек. Бот позволяет пользователям получать мгновенную сводку погоды, используя ввод названия города или отправку геолокации.

**Ключевые особенности:**
* 📍 **Автоматическая геолокация:** Определение погоды по координатам GPS.
* 🏙 **Поиск по городам:** Поддержка ввода названий на разных языках.
* 🚀 **Асинхронность:** Неблокирующие запросы (High Performance).
* 🎨 **UX/UI:** Интерактивные кнопки, статусы набора текста ("typing..."), красивая верстка ответов.

---

## 🛠 Технический стек

В проекте использованы актуальные технологии и подход "Clean Code":

| Технология | Назначение |
|------------|------------|
| **Python 3.11** | Основной язык разработки |
| **Aiogram 3.x** | Асинхронный фреймворк для Telegram API |
| **Aiohttp** | Асинхронный клиент для HTTP-запросов |
| **OpenWeatherMap** | Внешний API погодных данных |
| **Pydantic / Env** | Работа с переменными окружения (.env) |

---

## 📂 Структура проекта

```text
weather_bot/
├── assets/              # Графика для репозитория (обложка)
├── .env                 # Токены и секретные ключи (в gitignore)
├── .gitignore           # Исключение лишних файлов
├── main.py              # Точка входа: логика бота и хендлеры
├── weather_service.py   # Бизнес-логика: запросы к API
└── requirements.txt     # Зависимости проекта