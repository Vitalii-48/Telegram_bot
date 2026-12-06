from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from constants import GENRE_ITEMS, FOOD_ITEMS, DINING_OPTIONS
from keyboards import (
    build_inline_keyboard,
    build_food_keyboard,
    build_dining_keyboard,
    build_likes_keyboard,
    build_reply_keyboard
)

router = Router()

likes = 0

@router.message(Command("music"))
async def on_music(message: Message):
    keyboard = build_inline_keyboard()
    await message.answer(
        "Обери жанр музики що тобі подобається:",
        reply_markup=keyboard)


@router.message(Command("food"))
async def on_food(message: Message):
    keyboard = build_food_keyboard()
    await message.answer(
        "Оберіть опцію для замовлення:",
        reply_markup=keyboard)


@router.message(Command("task"))
async def on_food(message: Message):
    keyboard = build_reply_keyboard()
    await message.answer(
        "Виберіть завдання.",
        reply_markup=keyboard)


@router.callback_query(F.data.in_(GENRE_ITEMS.keys()))
async def on_genre(callback: CallbackQuery):
    genre = GENRE_ITEMS[callback.data]
    await callback.message.answer(f"Ви обрали жанр: {genre[1]}")
    await callback.answer("Музикантам оплески! 🎉")


@router.callback_query(F.data.in_(FOOD_ITEMS.keys()))
async def on_food_chosen(callback: CallbackQuery, state: FSMContext):
    food = FOOD_ITEMS[callback.data][1]
    keyboard = build_dining_keyboard()
    await state.update_data(food=food)
    await callback.message.edit_text(
        f"Ви обрали страву: {food}\n"
        f"Ви на місці, чи з собою?",
        reply_markup=keyboard)
    await callback.answer("Дякуємо за ваш вибір!")


@router.callback_query(F.data.in_(DINING_OPTIONS.keys()))
async def on_dining(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    food = data.get("food")
    if not food:
        await callback.answer("Почніть спочатку: /food", show_alert=True)
        return

    dining = DINING_OPTIONS[callback.data][1]
    await callback.message.edit_text(f"Ви обрали {food}: {dining}")
    await state.clear()
    await callback.answer("Дякуємо за ваш вибір!")


@router.callback_query(F.data =="like")
async def add_like(callback: CallbackQuery):
    global likes
    likes += 1
    await callback.message.edit_reply_markup(
        reply_markup=build_likes_keyboard(likes))
    await callback.answer()
