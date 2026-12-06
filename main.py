import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

PAGE_SIZE = 2

CATEGORIES = {
    "parks": {
        "name": "Парки",
        "places": {
            "gorky": "Парк Горького",
            "chernoe": "Парк «Чёрное озеро»",
            "pobedy": "Парк Победы",
            "millennium": "Парк Тысячелетия",
            "uritsky": "Парк Урицкого",
            "kyrlay": "Парк «Кырлай»",
        }
    },

    "squares": {
        "name": "Скверы",
        "places": {
            "lyadskoy": "Лядской сад",
            "tinchurin": "Сквер имени Карима Тинчурина",
            "glory": "Сквер Славы",
            "aksenov": "Сквер Аксенова",
            "fuchs": "Сквер Фукса",
        }
    },

    "embankments": {
        "name": "Набережные",
        "places": {
            "kremlin": "Кремлёвская набережная",
            "kazanka": "Набережная реки Казанки",
            "kaban": "Набережная озера Кабан",
            "old_tatar": "Набережная Старо-Татарской слободы",
            "volga": "Волжская набережная",
        }
    }

}

PLACES = {
    "gorky": "Парк Горького",
    "chernoe": "Парк «Чёрное озеро»",
    "kremlin": "Кремлёвская набережная",
    "pobedy": "Парк Победы",
    "lyadskoy": "Лядской сад",
    "tysyachyletiya": "Парк Тысячелетия",
}

RATING_QUESTION = (
    "Как вы оцениваете удобство скамеек?\n"
    "1 — очень плохо, 5 — отлично"
)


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

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Здравствуйте! Я бот «Городской взгляд». "
        "Помогите оценить удобство общественных пространств города.",
        reply_markup=categories_keyboard()
    )

@dp.callback_query(F.data.startswith("category:"))
async def cathegory(callback: CallbackQuery):
    key = callback.data.split(":")[1]
    category = CATEGORIES.get(key)

    if not category:
        await callback.answer(
            "Неизвестная категория. Попробуйте ещё раз.",
            show_alert=True
        )
        return
    
    await callback.message.edit_text(
        f"Вы выбрали категорию: {category['name']}\n"
        "Теперь выберите место",
        reply_markup=places_keyboard(key)
    )

#switch the pages
@dp.callback_query(F.data.startswith("places_page:"))
async def places_page(callback: CallbackQuery):
    category_key, page = callback.data.split(":")[1:]
    page = int(page)

    await callback.message.edit_reply_markup(
        reply_markup=places_keyboard(category_key, page)
    )

    await callback.answer()

#choosing a place
@dp.callback_query(F.data.startswith("place:"))
async def place(callback: CallbackQuery):
    print("CALLBACK:",callback.data)
    category_key = callback.data.split(":")[1]
    key = callback.data.split(":")[2]
    print("KEY:",key)
    place = CATEGORIES.get(category_key)["places"].get(key)
    print("PLACE:",place)

    if not place:
        await callback.answer(
            "Неизвестное место. Попробуйте ещё раз.",
            show_alert=True
        )
        return

    await callback.message.edit_text(
        f"Вы выбрали: {place}\n"
        "Теперь оцените удобство места"
    )

    await callback.answer()

@dp.message()
async def echo(message: Message):
    await message.answer(
        f"Вы написали: {message.text}"
    )

async def main():
    if not TOKEN:
        raise RuntimeError("Не найден BOT_TOKEN. Проверьте файл .env")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())