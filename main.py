import asyncio

from aiogram import Bot, Dispatcher

from handlers import router
from config import TOKEN

if not TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN. Проверьте файл .env")

bot = Bot(token=TOKEN)

dp = Dispatcher()
dp.include_router(router)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())