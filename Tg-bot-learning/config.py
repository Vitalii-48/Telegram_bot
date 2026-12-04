import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV = BASE_DIR/".env"
load_dotenv(ENV)

def load_config() -> str:
    BOT_TOKEN = os.getenv("MY_BOT_TOKEN")
    if not BOT_TOKEN:
        raise ValueError(
            f"Не задано змінну оточення MY_BOT_TOKEN у файлі {ENV}"
        )
    return BOT_TOKEN
