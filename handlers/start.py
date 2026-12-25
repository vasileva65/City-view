from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.exceptions import TelegramNetworkError
import logging

from data import CATEGORIES
from keyboards import categories_keyboard

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    if not CATEGORIES:
        await message.answer(
            "Категории мест не найдены. Повторите попытку позднее."
        )
        return
    
    try:
        await message.answer(
            "Здравствуйте! Я бот «Городской взгляд». "
            "Помогите оценить удобство общественных пространств города.",
            reply_markup=categories_keyboard()
        )
    except TelegramNetworkError:
        logging.exception("Не удалось отправить приветствие.")

