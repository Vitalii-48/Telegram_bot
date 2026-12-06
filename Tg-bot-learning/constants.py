from config import BASE_DIR

# main menu
BOT_COMMANDS = {
    "start": "Запуск бота",
    "help": "Помічник з командами",
    "add_recipe": "Додати рецепт",
    "demo": "Показати демо-команди",
}

# open after /demo
DEMO_COMMANDS = {
    "tags": "Форматування тексту",
    "site": "Туторіал сайту",
    "photo": "Отримати фото локально чи з інтернету",
    "meme": "Отримати мем",
    "music": "Обрати жанр музики",
    "food": "Обрати страву та формат подачі",
    "anketa": "Анкета",
    "cancel": "Скасувати поточну дію",
    "task": "Виконати завдання"
}


HTML_TAG_EXAMPLES: dict[str, str] = {
        "Жирний": "<b>важлива новина</b>",
        "Курсив": "<i>тиха підказка</i>",
        "Підкреслений": "<u>підкреслений текст</u>",
        "Закреслений": "<s>стара ціна</s>",
        "Моноширинний": "<code>/start</code>",
        "Блок коду": "<pre>print('ПРИВІТ! Це блок коду.')</pre>",
        "Посилання": '<a href="https://t.me">Telegram</a>',
        "Цитата": "<blockquote>Цитата з повідомлення</blockquote>",
        "Спойлер": "<tg-spoiler>прихований текст</tg-spoiler>",
}

R_KB_LIST ={
        "list": "📋 Мій список",
        "add_recipe": "📖 Додати рецепт",
        "delete_list": "🗑️ Все видалити"
}

CANCEL_BTN_TEXT = "❌ Відмінити опитування"

GENRE_ITEMS = {
    "genre_rock": ["🎸 Рок", "рок ⚡"],
    "genre_pop": ["🎤 Поп", "поп 🎶"],
    "genre_rap": ["🎧 Реп", "реп 🎤"],
    "genre_jazz": ["🎷 Джаз", "джаз 🎺"],
    "genre_classical": ["🎻 Класична музика", "класика 🎼"],
}

FOOD_ITEMS = {
    "pizza": ["🍕 Піца", "піцу 🧀"],
    "sushi": ["🍣 Суші", "суші 🥢"],
    "burger": ["🍔 Бургер", "бургер 🥩"],
    "pasta": ["🍝 Паста", "пасту 🍅"],
    "dessert": ["🍰 Десерт", "десерт 🍓"],
}

DINING_OPTIONS = {
    "dining_here": ["🍽️ В приміщенні", "в приміщенні 🏠"],
    "dining_takeaway": ["🥡 З собою", "з собою 🛍️"],
}

SAVED_PHOTO = "AgACAgIAAxkBAAIEpGsRXT3-NvLG4bVTXLkoSX1zvpUQAAImJ2sbWeaQSCoSu9-XOf8EAQADAgADeAADPQQ"

SAVED_STICKER = "CAACAgIAAxkBAAIEa2sQY2-499jes2WxlPpQfE3pmrVRAAImDAACeEl5SjABOKmPZFTCPQQ"

LOCAL_PHOTO = BASE_DIR / "images" / "photo_internet.jpg"