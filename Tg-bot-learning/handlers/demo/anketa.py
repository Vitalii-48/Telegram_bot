from aiogram import Router, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from constants import CANCEL_BTN_TEXT
from keyboards import cancel_keyboard
from states import Anketa

router = Router()


@router.message(Command("anketa"))
async def start_anketa(message: Message, state: FSMContext):
    await state.set_state(Anketa.name)
    await message.answer(
        "Привіт, заповнимо анкету\n"
        "Як тебе звати?",
        reply_markup=cancel_keyboard()
    )


@router.message(Command("cancel"))
@router.message(F.text == CANCEL_BTN_TEXT, StateFilter("*"))
async def cancel_button(message: Message, state: FSMContext):
    if await state.get_state() is None:
        await message.answer("Нічого скасовувати.")
        return

    await state.clear()
    await message.answer(
        "Анкета відмінена",
        reply_markup=ReplyKeyboardRemove())


@router.message(StateFilter(Anketa.name))
async def get_name(message: Message, state: FSMContext):
    raw_name = message.text
    if raw_name is None or not raw_name.strip().isalnum():
        await message.answer("Напиши, будь ласка, своє ім'я текстом.")
        return

    name = message.text.strip()
    await state.update_data(name=name)
    await state.set_state(Anketa.age)
    await message.answer(
        f"Приємно познайомитися, {name}!\n"
        f"Скільки тобі років?"
    )


@router.message(StateFilter(Anketa.age))
async def get_age(message: Message, state: FSMContext):
    if message.text is None:
        await message.answer("Будь ласка, введіть вік числом, наприклад: 20")
        return

    age_raw = message.text.strip()
    try:
        age = int(age_raw)
    except (ValueError, TypeError):
        await message.answer("Будь ласка, введіть вік числом, наприклад: 20")
        return

    if not 0 < age < 120:
        await message.answer("Вік має бути від 1 до 119. Введи ще раз.")
        return

    await state.update_data(age=age)

    if age >= 18:
        await message.answer("Ти вже не маленький")
    else:
        await message.answer("Тобі ще є що рости")

    await state.set_state(Anketa.favorite_number)
    await message.answer("Яке твоє улюблене число?")


@router.message(StateFilter(Anketa.favorite_number))
async def get_fav_number(message: Message, state: FSMContext):
    if message.text is None:
        await message.answer("Впишіть будь-яке число більше 0")
        return

    number_raw = message.text.strip() if message.text else ""
    if not number_raw.isdigit() or int(number_raw) <= 0:
        await message.answer("Це не схоже на додатне число. Має бути ціле число більше 0")
        return

    number = int(number_raw)
    await state.update_data(favorite_number=number)
    await state.set_state(Anketa.likes_food)
    await message.answer(f"Цікавий вибір — {number}. А яка твоя улюблена їжа?")


@router.message(StateFilter(Anketa.likes_food))
async def get_likes_food(message: Message, state: FSMContext):
    if message.text is None or not message.text.strip():
        await message.answer("Напиши, будь ласка, улюблену їжу текстом.")
        return

    await state.update_data(likes_food=message.text.strip())
    data = await state.get_data()
    await state.clear()
    await message.answer(
        f"Гарне знайомство, {data['name']}.\n"
        f"Тобі {data['age']} років.\n"
        f"Ти любиш {data['likes_food']}.\n"
        f"Твоє улюблене число — {data['favorite_number']}.",
        reply_markup=ReplyKeyboardRemove()
    )