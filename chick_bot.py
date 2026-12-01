import asyncio
import os

from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Привіт! Я Курча-помічник 🐤")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Я розумію /start и /help, а ще вмію вітатися.")


@router.message(F.text.lower().contains("привіт"))
async def hello(message: Message):
    await message.answer("И тобі привіт! 👋")


@router.message()
async def fallback(message: Message):
    await message.answer("Я поки вмію небагато, але скоро навчусь більшому 🐣")


async def  main():
    bot = Bot(token=os.environ["MY_BOT_TOKEN"])
    dp = Dispatcher()
    dp.include_router(router)
    print("Бот запущений")
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

