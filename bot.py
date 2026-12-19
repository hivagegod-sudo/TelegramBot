import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Copy .env.example to .env and add your token.")

dp = Dispatcher()

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🏠 Главная"), KeyboardButton(text="👤 Профиль")],
        [KeyboardButton(text="✨ Функции"), KeyboardButton(text="⚙️ Настройки")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выбери раздел…",
)

WELCOME = (
    "🌌 <b>Добро пожаловать!</b>\n\n"
    "Это главное меню нашего бота. Сейчас здесь базовая версия — "
    "дальше будем постепенно добавлять новые разделы и возможности.\n\n"
    "Выбери раздел в меню ниже 👇"
)

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(WELCOME, reply_markup=main_menu, parse_mode="HTML")

@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Нажми одну из кнопок меню. Если нужна помощь — напиши владельцу бота.")

@dp.message(F.text.in_({"🏠 Главная", "Главная"}))
async def home(message: Message):
    await message.answer(WELCOME, reply_markup=main_menu, parse_mode="HTML")

@dp.message(F.text.in_({"👤 Профиль", "Профиль"}))
async def profile(message: Message):
    user = message.from_user
    username = f"@{user.username}" if user.username else "не указан"
    await message.answer(
        f"👤 <b>Твой профиль</b>\n\n"
        f"Имя: {user.full_name}\n"
        f"Username: {username}\n"
        f"Telegram ID: <code>{user.id}</code>",
        parse_mode="HTML",
        reply_markup=main_menu,
    )

@dp.message(F.text.in_({"✨ Функции", "Функции"}))
async def features(message: Message):
    await message.answer(
        "✨ <b>Функции</b>\n\nПока раздел готовится. Новые инструменты добавим сюда.",
        parse_mode="HTML",
        reply_markup=main_menu,
    )

@dp.message(F.text.in_({"⚙️ Настройки", "Настройки"}))
async def settings(message: Message):
    await message.answer(
        "⚙️ <b>Настройки</b>\n\nНастройки появятся здесь в следующих версиях.",
        parse_mode="HTML",
        reply_markup=main_menu,
    )

@dp.message()
async def fallback(message: Message):
    await message.answer("Выбери раздел с помощью кнопок меню 👇", reply_markup=main_menu)

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
