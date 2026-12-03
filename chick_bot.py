import asyncio
import os

from aiogram import Bot, Dispatcher, F, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.utils.markdown import html_decoration as hd
from aiogram.types import Message, FSInputFile
from aiogram.enums import ParseMode
from dotenv import load_dotenv

from bot_data import HTML_TAG_EXAMPLES, SAVED_STICKER, SAVED_PHOTO, LOCAL_PHOTO

load_dotenv()

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Привіт! Я Курча-помічник 🐤")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Я розумію /start і /help, а ще вмію вітатися.")


@router.message(Command("tags"))
async def cmd_tags(message: Message):
    text = "Форматування тексту за допомогою тегів HTML:\n\n"
    for name, example in HTML_TAG_EXAMPLES.items():
        text += f"{name}: {example}\n"
    await message.answer(text)


@router.message(Command("schedule"))
async def schedule_handler(message: Message):
    await message.answer(
        "Я <b>курча помічник</b> 🐤\n"
        "Сьогодні: <i>прибирання</i> і <i>підготовка</i>\n "
        "Завданяня:<code>№3</code>"
    )

@router.message(Command("site"))
async def get_site_handler(message: Message):
    url = "https://codechick.io/tutorials/telegram-bots/"
    await message.answer(f"Ось наш сайт: {url}")


@router.message(Command("photo"))
async def send_photo(message: Message, command: CommandObject):
    if command.args:
        await message.answer_photo(
            photo=FSInputFile(LOCAL_PHOTO),
            caption="Ось фото для тебе з компютера!")
    else:
        await message.answer_photo(
            photo=SAVED_PHOTO,
            caption="Ось фото для тебе з інтернету!")


@router.message(Command("meme"))
async def send_meme(message: Message):
    await message.answer_sticker(sticker=SAVED_STICKER)
    await message.answer("Ось мем для тебе!")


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
    if not recipe_title:
        await message.answer("Помилка! Вкажіть назву рецепта перед ':'.")
        return

    ingredients = [ing.strip() for ing in recipe_ingredient.split(",")if ing.strip()]

    if len(ingredients) < 2:
        await message.answer("Потрібно вказати два або більше інгредієнтів.")
        return

    safe_title = hd.quote(recipe_title)
    ingradients_line = "\n".join([f"<i>{hd.quote(ingredient)}</i>" for ingredient in ingredients])
    await message.answer(f"Рецепт <b>{safe_title}</b> додано до списку з такими інгредієнтами:\n"
                         f"{ingradients_line}")


@router.message(F.text.lower().contains("привіт"))
async def hello(message: Message):
    await message.answer("І тобі привіт! 👋")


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
async def inspect_message(message: Message):
    if message.text:
        print(f"[TEXT] text={message.text!r}")
        await message.answer(f"Ти надіслав текст: {message.text!r}")
    elif message.photo:
        best_photo = message.photo[-1]
        print(
            f"[PHOTO] count={len(message.photo)}, "
            f"best_size={best_photo.width}x{best_photo.height}, "
            f"file_id={best_photo.file_id}, caption={message.caption!r}"
        )
        if message.caption:
            await message.answer(f"Ти надіслав фото з підписом: {message.caption!r}")
        else:
            await message.answer("Ти надіслав фото - гарне!")

    elif message.document:
        doc = message.document
        print(
            f"[DOCUMENT] name={doc.file_name}, size={doc.file_size}, "
            f"mime={doc.mime_type}, file_id={doc.file_id}"
        )
        await message.answer(f"Ти надіслав документ: {doc.file_name}")
    elif message.sticker:
        st = message.sticker
        print(
            f"[STICKER] emoji={st.emoji}, animated={st.is_animated}, "
            f"video={st.is_video}, file_id={st.file_id}"
        )
        await message.answer(f"Ти надіслав стікер: {st.emoji}")
    elif message.voice:
        vo = message.voice
        print(f"[VOICE] duration={vo.duration}s, file_id={vo.file_id}")
        await message.answer(f"Ти надіслав голосове повідомлення: {vo.duration}s")
    elif message.video:
        vi = message.video
        print(
            f"[VIDEO] duration={vi.duration}s, size={vi.width}x{vi.height}, "
            f"file_id={vi.file_id}"
        )
        await message.answer(f"Ти надіслав відео: {vi.duration}s")
    else:
        print(f"[OTHER] {message.model_dump(exclude_none=True)}")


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

