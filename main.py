import asyncio

from aiogram import Bot, Dispatcher

from handlers.start import router as start_router
from handlers.categories import router as categories_router
from handlers.places import router as places_router

from config import TOKEN

if not TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN. Проверьте файл .env")

bot = Bot(token=TOKEN)

dp = Dispatcher()
dp.include_router(start_router)
dp.include_router(categories_router)
dp.include_router(places_router)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())