import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

BOT_TOKEN = "8081810021:AAFgNKWCXgpZM__rXBDStzKZCrJKfvbYLDM"
ADMIN_ID = 7211794759  # твой Telegram ID

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ─────────── СТАРТ И МИНИ-ПРИЛОЖЕНИЕ ───────────
@dp.message(Command("start"))
async def start(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Открыть магазин 🌸", web_app={"url": "https://inhouseee-l5qn.vercel.app"})]
    ])
    await message.answer("Добро пожаловать! Нажмите кнопку, чтобы открыть мини-приложение:", reply_markup=kb)

# ─────────── НЕИЗВЕСТНЫЕ СООБЩЕНИЯ ───────────
@dp.message()
async def unknown(message: Message):
    await message.answer("Используйте кнопку ниже, чтобы открыть магазин 🌸")

# ─────────── ЗАПУСК ───────────
async def main():
    logger.info("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())