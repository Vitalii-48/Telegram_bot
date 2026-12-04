from config import BASE_DIR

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

SAVED_PHOTO = "AgACAgIAAxkBAAIEpGsRXT3-NvLG4bVTXLkoSX1zvpUQAAImJ2sbWeaQSCoSu9-XOf8EAQADAgADeAADPQQ"

SAVED_STICKER = "CAACAgIAAxkBAAIEa2sQY2-499jes2WxlPpQfE3pmrVRAAImDAACeEl5SjABOKmPZFTCPQQ"

LOCAL_PHOTO = BASE_DIR / "images" / "photo_internet.jpg"