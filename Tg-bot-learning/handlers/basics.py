from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from keyboards import build_reply_keyboard


router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    keyboard = build_reply_keyboard()
    await message.answer(
        "Привіт! Я Курча-помічник 🐤\n"
        "Що будемо робити сьогодні?",
        reply_markup=keyboard
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Я розумію /start і /help, а ще вмію вітатися.")


@router.message(F.text.lower().contains("привіт"))
async def hello(message: Message):
    await message.answer("І тобі привіт! 👋")
