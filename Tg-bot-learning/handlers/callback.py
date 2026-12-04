from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from constants import GENRE_ITEMS, FOOD_ITEMS, DINING_OPTIONS
from keyboards import build_inline_keyboard, build_food_keyboard, build_dining_keyboard, build_likes_keyboard

router = Router()

food_choice = ""
likes = 0

@router.message(Command("music"))
async def on_music(message: Message):
    keyboard = build_inline_keyboard()
    await message.answer(
        "Оберіть жанр музики тобі подобається:",
        reply_markup=keyboard)


@router.message(Command("food"))
async def on_food(message: Message):
    keyboard = build_food_keyboard()
    await message.answer(
        "Оберіть опцію для замовлення:",
        reply_markup=keyboard)


@router.callback_query(F.data.startswith("genre_"))
async def on_genre(callback: CallbackQuery):
    genre = GENRE_ITEMS.get(callback.data, ["Щось цікаве", "Щось цікаве"])
    await callback.message.answer(f"Ви обрали жанр: {genre[1]}")
    await callback.answer("Музикантам оплески! 🎉")


@router.callback_query(F.data.in_(FOOD_ITEMS.keys()))
async def on_food_chosen(callback: CallbackQuery):
    global food_choice
    food = FOOD_ITEMS.get(callback.data, ["Щось новеньке", "Щось новеньке"])
    keyboard = build_dining_keyboard()
    food_choice = food[1]
    await callback.message.edit_text(
        f"Ви обрали страву: {food_choice}\n"
        f"Ви на місці, чи з собою?",
        reply_markup=keyboard)
    await callback.answer("Дякуємо за ваш вибір!")


@router.callback_query(F.data.in_(DINING_OPTIONS.keys()))
async def on_dining(callback: CallbackQuery):
    global food_choice
    dining = DINING_OPTIONS[callback.data]
    await callback.message.edit_text(f"Ви обрали {food_choice}: {dining[1]}")
    food_choice = ""
    await callback.answer("Дякуємо за ваш вибір!")


@router.callback_query(F.data =="like")
async def add_like(callback: CallbackQuery):
    global likes
    likes += 1
    await callback.message.edit_reply_markup(
        reply_markup=build_likes_keyboard(likes))
    await callback.answer()
