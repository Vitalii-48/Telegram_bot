from aiogram import Router
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from states import Anketa

router = Router()


@router.message(Command("anketa"))
async def start_anketa(message: Message, state: FSMContext):
    await state.set_state(Anketa.name)
    await message.answer(
        "Привіт, заповнимо анкету\n"
        "Як тебе звати?"
    )


@router.message(StateFilter(Anketa.name))
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Anketa.age)
    await message.answer(
        f"Приємно познайомитися {message.text.strip()}!\n"
        f"Скільки тобі років?"
    )

@router.message(StateFilter(Anketa.age))
async def get_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Будь ласка, введіть вік числом, наприклад: 20")
        return

    age = int(message.text)
    await state.update_data(age=age)

    if age >= 18:
        await message.answer("Ти вже не маленький")
    else:
        await message.answer("Тобі ще є що рости")

    await state.set_state(Anketa.likes_food)
    await message.answer("Яку їжу ти полюбляєш?")

@router.message(StateFilter(Anketa.likes_food))
async def get_likes_food(message: Message, state: FSMContext):
    await state.update_data(likes_food=message.text.strip())
    data = await state.get_data()
    await state.clear()
    await message.answer(
        f"Гарне знайомство {data['name']}."
        f"Тобі {data['age']} років. Тобі подобається {data['likes_food']}"
    )



