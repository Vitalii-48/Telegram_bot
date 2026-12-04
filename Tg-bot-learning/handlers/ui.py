from aiogram import F, Router
from aiogram.types import Message, ReplyKeyboardRemove

from constants import R_KB_LIST

router = Router()

@router.message(F.text == R_KB_LIST['list'])
async def show_list(message: Message):
    await message.answer("Ось твій список. Він пустий.")


@router.message(F.text == R_KB_LIST['add_recipe'])
async def add_recipe(message: Message):
    await message.answer(
        "Будь ласка, надішліть рецепт подібною командою \n"
        "/add_recipe Назва: інгредієнт1, інгредієнт2, ..."
    )


@router.message(F.text == R_KB_LIST['delete_list'])
async def delete_list(message: Message):
    await message.answer(
        "Список очищено.\n"
        "Ховаю Меню",
        reply_markup=ReplyKeyboardRemove(),
    )




