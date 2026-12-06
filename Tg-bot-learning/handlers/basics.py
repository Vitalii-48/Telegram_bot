from aiogram import Bot, F, Router
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, BotCommandScopeChat

from constants import BOT_COMMANDS


router = Router()

@router.message(CommandStart())
async def start_handler(message: Message, state: FSMContext, bot: Bot):
    await state.clear()
    await bot.delete_my_commands(scope=BotCommandScopeChat(chat_id=message.chat.id))
    await message.answer("Почнемо?")


@router.message(Command("help"))
async def cmd_help(message: Message):
    lines = [f"/{command} — {description}" for command, description in BOT_COMMANDS.items()]
    await message.answer("Ось що я вмію:\n" + "\n".join(lines))


@router.message(StateFilter(None), F.text.lower().contains("привіт"))
async def hello(message: Message):
    await message.answer("І тобі привіт! 👋")
