from aiogram.types import InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

from constants import CANCEL_BTN_TEXT, DINING_OPTIONS, GENRE_ITEMS, FOOD_ITEMS, R_KB_LIST


def build_reply_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    for button in R_KB_LIST.values():
        builder.add(KeyboardButton(text=button))
    builder.adjust(2,1)
    return builder.as_markup(
        resize_keyboard=True,
        input_field_placeholder="Введіть команду або натисніть кнопку...")


def build_inline_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, item in GENRE_ITEMS.items():
        builder.button(text=item[0], callback_data=key)
    builder.adjust(2, 2)
    return builder.as_markup()


def build_food_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, item in FOOD_ITEMS.items():
        builder.button(text=item[0], callback_data=key)
    builder.adjust(2)
    return builder.as_markup()


def build_dining_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, item in DINING_OPTIONS.items():
        builder.button(text=item[0], callback_data=key)
    builder.adjust(2)
    return builder.as_markup()


def build_likes_keyboard(likes: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=f"👍 {likes}", callback_data="like")
    return builder.as_markup()


def cancel_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text=CANCEL_BTN_TEXT))
    return builder.as_markup(resize_keyboard=True)
