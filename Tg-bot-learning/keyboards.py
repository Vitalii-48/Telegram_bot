from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from constants import R_KB_LIST

def build_reply_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    for _, button in R_KB_LIST.items():
        builder.add(KeyboardButton(text=button))
    builder.adjust(2,1)
    return builder.as_markup(
        resize_keyboard=True,
        input_field_placeholder="Введіть команду або натисніть кнопку...")