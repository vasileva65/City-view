import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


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


def places_keyboard():
    """Список мест, каждая кнопка в отдельной строке"""
    builder = InlineKeyboardBuilder()
    for value in range(1, 6):
        builder.button(text=str(value), callback_data=f"rate:benches:{value}")
    builder.adjust(5)
    return builder.as_markup()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Здравствуйте! Я бот «Городской взгляд». "
        "Помогите оценить удобство общественных пространств города."
    )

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