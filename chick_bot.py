import asyncio
import os

from aiogram import Bot, Dispatcher, Router, F
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.utils.markdown import html_decoration as hd
from aiogram.types import Message
from aiogram.enums import ParseMode
from dotenv import load_dotenv

from bot_data import HTML_TAG_EXAMPLES

load_dotenv()

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Привіт! Я Курча-помічник 🐤")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Я розумію /start и /help, а ще вмію вітатися.")


@router.message(Command("tags"))
async def cmd_tags(message: Message):
    text = "Форматування тексту за допомогою тегів HTML:\n\n"
    for name, example in HTML_TAG_EXAMPLES.items():
        text += f"{name}: {example}\n"
    await message.answer(text)


@router.message(Command("schedule"))
async def schedule_handler(message: Message):
    await message.answer(
        "Я <b>курча помічнтк</b> 🐤\n"
        "Сьогодні: <i>прибирання</i> і <i>підготовка</i>\n "
        "Завданяня:<code> №3</code>"
    )


@router.message(Command("add_recipe"))
async def add_recipe_handler(message: Message, command: CommandObject):
    if command.args is None:
        await message.answer(
            "Будь ласка, надішліть рецепт подібною командою \n"
            " /add_recipe  Пиріг 'Cтудент': мука, молоко, яйця, цукор"
        )
        return

    if ":" not in command.args:
        await message.answer("Помилка! Потрібно вказати ':' після назви рецепта.")
        return

    recipe_title, recipe_ingredient = command.args.split(":", 1)
    recipe_title = recipe_title.strip()

    ingredients = [ing.strip() for ing in recipe_ingredient.split(",")]

    if len(ingredients) < 2:
        await message.answer("Потрібно вказати два або більше інгредієнтів.")
        return

    ingradients_line = "\n".join([f"<i>{ingredient}</i>" for ingredient in ingredients])
    await message.answer(f"Рецепт <b>{recipe_title}</b> додано до списку з такими інгредієнтами:\n"
                         f"{ingradients_line}")



@router.message(F.text.lower().contains("привіт"))
async def hello(message: Message):
    await message.answer("И тобі привіт! 👋")


@router.message(F.text)
async def echo_handler(message: Message):
    safe = hd.quote(message.text)

    # text transformation
    text = message.text
    loud = text.upper()
    reversed_text = text[::-1]
    count = len(text.split())
    answer = (
        f"Ти написав: <b>{safe}</b>\n"
        f"<u>Його трансформація:</u>\n"
        f"Капсом: {loud}\n"
        f"Навпаки: {reversed_text}\n"
        f"Слів: {count}"
    )
    await message.answer(answer)


@router.message()
async def fallback(message: Message):
    await message.answer("Я поки вмію небагато, але скоро навчусь більшому 🐣")


async def  main():
    bot = Bot(
        token=os.environ["MY_BOT_TOKEN"],
        default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    dp.include_router(router)
    print("Бот запущений")
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

