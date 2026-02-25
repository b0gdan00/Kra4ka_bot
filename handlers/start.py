"""
Обробник команди /start та виклику по слову "бот".

Відповідає за перше взаємодію користувача з ботом.
"""

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards import get_main_menu_kb

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """Обробник команди /start — показати головне меню."""
    await message.answer(
        text=(
            "🏠 <b>Головне меню</b>\n\n"
            "Обери дію:"
        ),
        reply_markup=get_main_menu_kb(),
    )


@router.message(F.text.lower() == "бот")
async def trigger_bot(message: Message) -> None:
    """Виклик меню по слову 'бот'."""
    await message.answer(
        text=(
            "🏠 <b>Головне меню</b>\n\n"
            "Обери дію:"
        ),
        reply_markup=get_main_menu_kb(),
    )
