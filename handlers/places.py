from aiogram import Router
from aiogram.types import CallbackQuery
from aiogram import F

from keyboards import places_keyboard
from data import CATEGORIES

router = Router()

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