from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup

from constants import R_KB_LIST, GENRE_ITEMS, DINING_OPTIONS, FOOD_ITEMS


def build_reply_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    for _, button in R_KB_LIST.items():
        builder.add(KeyboardButton(text=button))
    builder.adjust(2,1)
    return builder.as_markup(
        resize_keyboard=True,
        input_field_placeholder="Введіть команду або натисніть кнопку...")


def build_inline_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for text, call_d in GENRE_ITEMS.items():
        builder.button(text=call_d[0], callback_data=text)
    builder.adjust(2, 2)
    return builder.as_markup()


def build_food_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for text, call_d in FOOD_ITEMS.items():
        builder.button(text=call_d[0], callback_data=text)
    builder.adjust(2)
    return builder.as_markup()


def build_dining_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for text, call_d in DINING_OPTIONS.items():
        builder.button(text=call_d[0], callback_data=text)
    builder.adjust(2)
    return builder.as_markup()
