# About this project
- Telegram bots in Python (проєкти: Telegram-боти).
- `chick_bot.py` uses aiogram 3 (use `@router.message()`, not `@dp.message_handler`).
- `FL_bot_site.py` and `FL_bot_ins.py` use pyTelegramBotAPI (`telebot`).
- Tokens are stored in `.env` and loaded with `load_dotenv()`. Never read or print `.env`.
- Python 3.13, virtual environment in `.venv`.