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

PAGE_SIZE = 5

PLACES = {
    "gorky": "Парк Горького",
    "chernoe": "Парк «Чёрное озеро»",
    "kremlin": "Кремлёвская набережная",
    "pobedy": "Парк Победы",
    "lyadskoy": "Лядской сад",
}

RATING_QUESTION = (
    "Как вы оцениваете удобство скамеек?\n"
    "1 — очень плохо, 5 — отлично"
)


def places_keyboard(page: int = 0):
    builder = InlineKeyboardBuilder()

    places = list(PLACES.items())
    
    start = page * PAGE_SIZE
    end = start + PAGE_SIZE

    for key, name in places[start:end]:
        builder.button(
            text=name,
            callback_data=f"place:{key}"
        )

    builder.adjust(1)

    if page > 0 or end < len(places):
        buttons = []

        if page > 0:
            buttons.append(
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data=f"places_page:{page - 1}"
                )
            )
        
        if end < len(places):
            buttons.append(
                InlineKeyboardButton(
                    text="Далее ➡️",
                    callback_data=f"places_page:{page + 1}"
                )
            )
        
        builder.row(*buttons)

    return builder.as_markup()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Здравствуйте! Я бот «Городской взгляд». "
        "Помогите оценить удобство общественных пространств города.",
        reply_markup=places_keyboard(0)
    )

#switch the pages
@dp.callback_query(F.data.startswith("places_page:"))
async def places_page(callback: CallbackQuery):
    page = int(callback.data.split(":")[1])

    await callback.message.edit_reply_markup(
        reply_markup=places_keyboard(page)
    )

    await callback.answer()

#choosing a place
@dp.callback_query(F.data.startswith("place:"))
async def place(callback: CallbackQuery):
    key = callback.data.split(":")[1]
    place = PLACES.get(key)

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