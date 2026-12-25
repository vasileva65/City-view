from data import CATEGORIES

from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

PAGE_SIZE = 2

def categories_keyboard():
    builder = InlineKeyboardBuilder()

    for category_key, category_info in CATEGORIES.items():
        builder.button(
            text=category_info["name"],
            callback_data=f"category:{category_key}"
        )

    builder.adjust(1)
    return builder.as_markup()

def places_keyboard(category_key, page: int = 0):
    builder = InlineKeyboardBuilder()

    category = CATEGORIES[category_key]
    places = list(category["places"].items())
    
    start = page * PAGE_SIZE
    end = start + PAGE_SIZE

    for key, name in places[start:end]:
        builder.button(
            text=name,
            callback_data=f"place:{category_key}:{key}"
        )

    builder.adjust(1)

    if page > 0 or end < len(places):
        buttons = []

        if page > 0:
            buttons.append(
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data=f"places_page:{category_key}:{page - 1}"
                )
            )
        
        if end < len(places):
            buttons.append(
                InlineKeyboardButton(
                    text="Далее ➡️",
                    callback_data=f"places_page:{category_key}:{page + 1}"
                )
            )
        
        builder.row(*buttons)

    return builder.as_markup()