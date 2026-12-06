from aiogram import F, Router
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from constants import BOT_COMMANDS
from keyboards import build_reply_keyboard


router = Router()

@router.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    await state.clear()
    keyboard = build_reply_keyboard()
    await message.answer(
        "Привіт! Я Курча-помічник 🐤\n"
        "Що будемо робити сьогодні?",
        reply_markup=keyboard
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    lines = [f"/{command} — {description}" for command, description in BOT_COMMANDS.items()]
    await message.answer("Ось що я вмію:\n" + "\n".join(lines))


@router.message(StateFilter(None), F.text.lower().contains("привіт"))
async def hello(message: Message):
    await message.answer("І тобі привіт! 👋")
