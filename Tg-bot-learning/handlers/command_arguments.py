from aiogram import Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils.markdown import html_decoration as hd


router = Router()

@router.message(Command("add_recipe"))
async def add_recipe_handler(message: Message, command: CommandObject):
    if command.args is None:
        await message.answer(
            "Будь ласка, надішліть рецепт подібною командою \n"
            " /add_recipe  Пиріг 'Студент': мука, молоко, яйця, цукор"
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
    await message.answer(
        f"Рецепт <b>{safe_title}</b> додано до списку з такими інгредієнтами:\n"
        f"{ingradients_line}",
        reply_markup=ReplyKeyboardRemove()
    )
