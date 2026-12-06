from aiogram import F, Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, FSInputFile

from constants import LOCAL_PHOTO, SAVED_PHOTO, SAVED_STICKER
from handlers.demo import inline
from keyboards import build_likes_keyboard

router = Router()

@router.message(Command("photo"))
async def send_photo(message: Message, command: CommandObject):
    if command.args:
        await message.answer_photo(
            photo=FSInputFile(LOCAL_PHOTO),
            caption="Ось фото для тебе з комп'ютера!")
    else:
        await message.answer_photo(
            photo=SAVED_PHOTO,
            caption="Ось фото для тебе з інтернету!")


@router.message(Command("meme"))
async def send_meme(message: Message):
    await message.answer_sticker(sticker=SAVED_STICKER)
    await message.answer(
        "Ось мем для тебе! Подобається?",
        reply_markup=build_likes_keyboard(inline.likes))


@router.message(F.photo | F.document | F.sticker | F.voice | F.video)
async def inspect_message(message: Message):
    if message.photo:
        if message.caption:
            await message.answer(f"Ти надіслав фото з підписом: {message.caption!r}")
        else:
            await message.answer("Ти надіслав фото - гарне!")

    elif message.document:
        doc = message.document
        await message.answer(f"Ти надіслав документ: {doc.file_name}")

    elif message.sticker:
        st = message.sticker
        await message.answer(f"Ти надіслав стікер: {st.emoji}")

    elif message.voice:
        vo = message.voice
        await message.answer(f"Ти надіслав голосове повідомлення: {vo.duration}s")

    elif message.video:
        vi = message.video
        await message.answer(f"Ти надіслав відео: {vi.duration}s")

