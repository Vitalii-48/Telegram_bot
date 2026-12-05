from aiogram.fsm.state import StatesGroup, State

class Anketa(StatesGroup):
    name = State()
    age = State()
    likes_food = State()
    favorite_number = State()