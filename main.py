import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters import Command

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = "8650670027:AAE9CZb1PlyC9qA8928e1LrkX6U0Z6KdoPw"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message):
    await message.answer("🚀 MedScan AI бот запущен и работает!")

@dp.message(Command("help"))
async def cmd_help(message):
    await message.answer("📋 Доступные команды:\n/start - Начать\n/help - Помощь")

async def main():
    print("Бот запускается...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
