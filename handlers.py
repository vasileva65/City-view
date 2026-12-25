from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram import F
from aiogram.exceptions import TelegramNetworkError
import logging

from data import CATEGORIES
from keyboards import categories_keyboard, places_keyboard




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


@router.callback_query(F.data.startswith("category:"))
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
@router.callback_query(F.data.startswith("places_page:"))
async def places_page(callback: CallbackQuery):
    category_key, page = callback.data.split(":")[1:]
    page = int(page)

    await callback.message.edit_reply_markup(
        reply_markup=places_keyboard(category_key, page)
    )

    await callback.answer()

#choosing a place
@router.callback_query(F.data.startswith("place:"))
async def place(callback: CallbackQuery):
    category_key = callback.data.split(":")[1]
    key = callback.data.split(":")[2]
    
    place = CATEGORIES.get(category_key)["places"].get(key)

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

@router.message()
async def echo(message: Message):
    await message.answer(
        f"Вы написали: {message.text}"
    )