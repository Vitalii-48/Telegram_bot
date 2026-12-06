import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV = BASE_DIR/".env"
load_dotenv(ENV)

def load_config() -> str:
    token = os.getenv("MY_BOT_TOKEN")
    if not token:
        raise ValueError(
            f"Не задано змінну оточення MY_BOT_TOKEN у файлі {ENV}"
        )
    return token
