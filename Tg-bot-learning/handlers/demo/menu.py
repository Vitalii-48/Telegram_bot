from aiogram import Bot, Router
from aiogram.filters import Command
from aiogram.types import BotCommand, BotCommandScopeChat, Message

from constants import BOT_COMMANDS, DEMO_COMMANDS

router = Router()


@router.message(Command("demo"))
async def open_demo(message: Message, bot: Bot):
    all_commands = BOT_COMMANDS | DEMO_COMMANDS
    await bot.set_my_commands(
        [BotCommand(command=command, description=description)
         for command, description in all_commands.items()],
        scope=BotCommandScopeChat(chat_id=message.chat.id),
    )
    lines = [f"/{command} — {description}" for command, description in DEMO_COMMANDS.items()]
    await message.answer(
        "Демо-команди відкрито 🎬\n" + "\n".join(lines) + "\n\n"
        "Звичайне меню повернеться після /start."
    )