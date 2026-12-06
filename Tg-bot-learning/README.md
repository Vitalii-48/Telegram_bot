# Telegram Bot Learning

A small learning project: a Telegram bot built with [aiogram 3](https://docs.aiogram.dev/) while following a Python bot course.

## Features

**Core**
- `/start`, `/help`, `/menu` — greeting, command list, reply keyboard
- `/add_recipe` — add an item with a title and details (storage coming soon)

**Demo** (practice examples, enabled with `/demo`)
- Text formatting with HTML tags, echo handler
- Photos, stickers, reply and inline keyboards
- Editing messages, a like counter
- FSM form (`/anketa`) with validation and `/cancel`

## Project structure

```
Tg-bot-learning/
├── chick_bot.py         # entry point: creates the bot, connects routers
├── config.py            # loads the token from .env
├── constants.py         # commands, button texts, menu data
├── keyboards.py         # reply and inline keyboard builders
├── states.py            # FSM states for the /anketa form
├── requirements.txt     # dependencies
├── README.md            # project overview
└── handlers/
    ├── basics.py        # /start, /help, /menu, greeting
    ├── recipes.py       # /add_recipe (add an item)
    ├── ui.py            # reply keyboard button handlers
    └── demo/            # learning examples (enabled with /demo)
        ├── __init__.py  # collects all demo routers
        ├── menu.py      # /demo: expands the command menu
        ├── anketa.py    # FSM form with validation and cancel
        ├── formatting.py# HTML tags, /site, echo (must be last)
        ├── inline.py    # inline buttons: /music, /food, likes
        └── media.py     # /photo, /meme, incoming media
```

## Setup

1. Create a bot with [@BotFather](https://t.me/BotFather) and copy the token.
2. Add a `.env` file in the repository root:
   ```
   MY_BOT_TOKEN=your_token_here
   ```
3. Install dependencies and run:
   ```
   pip install -r requirements.txt
   python chick_bot.py
   ```

Set `DEMO = False` in `chick_bot.py` to turn the demo handlers off.

## Roadmap

- [ ] SQLite storage for items
- [ ] External API integration
- [ ] Logging and error handling
- [ ] Deployment