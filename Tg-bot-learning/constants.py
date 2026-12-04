from config import BASE_DIR

BOT_COMMANDS = {
    "start": "Запуск бота",
    "help": "Помічник з командами",
    "tags": "Форматування тексту",
    "site": "Тортуріал сайту",
    "photo": "Отримати фото локально чи з інтеренету",
    "meme": "Отримати мем",
    "add_recipe": "Додати рецепт",
    "music": "Обрати жанр музики",
    "food": "Обрати страву та формат подачі"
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

GENRE_ITEMS = {
    "genre_rock": ["🎸 Рок", "рок ⚡"],
    "genre_pop": ["🎤 Поп", "поп 🎶"],
    "genre_rap": ["🎧 Реп", "реп 🎤"],
    "genre_jazz": ["🎷 Джаз", "джаз 🎺"],
    "genre_classical": ["🎻 Класична музика", "класика 🎼"],
}

FOOD_ITEMS = {
    "food_pizza": ["🍕 Піца", "піцу 🧀"],
    "food_sushi": ["🍣 Суші", "суші 🥢"],
    "food_burger": ["🍔 Бургер", "бургер 🥩"],
    "food_pasta": ["🍝 Паста", "пасту 🍅"],
    "food_dessert": ["🍰 Десерт", "десерт 🍓"],
}

DINING_OPTIONS = {
    "dining_here": ["🍽️ В приміщенні", "в приміщенні 🏠"],
    "dining_takeaway": ["🥡 З собою", "з собою 🛍️"],
}

SAVED_PHOTO = "AgACAgIAAxkBAAIEpGsRXT3-NvLG4bVTXLkoSX1zvpUQAAImJ2sbWeaQSCoSu9-XOf8EAQADAgADeAADPQQ"

SAVED_STICKER = "CAACAgIAAxkBAAIEa2sQY2-499jes2WxlPpQfE3pmrVRAAImDAACeEl5SjABOKmPZFTCPQQ"

LOCAL_PHOTO = BASE_DIR / "images" / "photo_internet.jpg"