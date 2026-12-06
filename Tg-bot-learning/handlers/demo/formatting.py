from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.markdown import html_decoration as hd

from constants import HTML_TAG_EXAMPLES


router = Router()

@router.message(Command("tags"))
async def cmd_tags(message: Message):
    text = "Форматування тексту за допомогою тегів HTML:\n\n"
    for name, example in HTML_TAG_EXAMPLES.items():
        text += f"{name}: {example}\n"
    await message.answer(text)


@router.message(Command("site"))
async def get_site_handler(message: Message):
    url = "https://codechick.io/tutorials/telegram-bots/"
    await message.answer(f"Ось наш сайт: {url}")


@router.message(F.text, ~F.text.startswith("/"))
async def echo_handler(message: Message):
    text = message.text
    safe = hd.quote(text)
    loud = hd.quote(text.upper())
    reversed_text = hd.quote(text[::-1])
    count = len(text.split())
    answer = (
        f"Ти написав: <b>{safe}</b>\n"
        f"<u>Його трансформація:</u>\n"
        f"Капсом: {loud}\n"
        f"Навпаки: {reversed_text}\n"
        f"Слів: {count}"
    )
    await message.answer(answer)


