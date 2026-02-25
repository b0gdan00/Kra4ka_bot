"""
Обробник команди /start.

Відповідає за перше знайомство користувача з ботом.
Надсилає привітальне повідомлення з головним меню.
"""

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from keyboards import get_main_menu_kb

# Кожен модуль-обробник має власний роутер
router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """
    Обробник команди /start.
    
    Вітає користувача та відображає головне меню.
    """
    await message.answer(
        text=(
            f"👋 Привіт, <b>{message.from_user.full_name}</b>!\n\n"
            "Ласкаво просимо до боту групи <b>Kra4ka</b> 🎉\n\n"
            "Обери дію з меню нижче:"
        ),
        reply_markup=get_main_menu_kb(),
    )
