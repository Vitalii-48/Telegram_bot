import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand

from config import load_config
from constants import BOT_COMMANDS
from handlers.basics import router as basics_router
from handlers.format_text import router as format_router
from handlers.command_arguments import router as cmd_arg_router
from handlers.media import router as media_router
from handlers.ui import router as ui_router
from handlers.callback import router as callback_router
from handlers.fsm import router as fsm_router


async def setup_commands(bot):
    commands = [
        BotCommand(command=command, description=description)
        for command, description in BOT_COMMANDS.items()
    ]
    await bot.set_my_commands(commands)


async def  main():
    bot = Bot(
        token=load_config(),
        default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(basics_router)
    dp.include_router(cmd_arg_router)
    dp.include_router(ui_router)
    dp.include_router(media_router)
    dp.include_router(callback_router)
    dp.include_router(fsm_router)
    dp.include_router(format_router)



    dp.startup.register(setup_commands)

    print("Бот запущений")
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

