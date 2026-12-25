from aiogram import Router
from aiogram.types import CallbackQuery
from aiogram import F

from data import CATEGORIES
from keyboards import places_keyboard

router = Router()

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