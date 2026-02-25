"""
Обробник головного меню.

Обробляє натискання на кнопки головного меню
та навігацію між розділами.
"""

from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards import get_main_menu_kb, get_back_kb

router = Router(name="menu")


# ──────────────────────────────────────────────
#  Повернення до головного меню
# ──────────────────────────────────────────────

@router.callback_query(F.data == "menu:main")
async def cb_main_menu(callback: CallbackQuery) -> None:
    """Повернутися до головного меню."""
    await callback.message.edit_text(
        text=(
            "🏠 <b>Головне меню</b>\n\n"
            "Обери дію:"
        ),
        reply_markup=get_main_menu_kb(),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  Інформація
# ──────────────────────────────────────────────

@router.callback_query(F.data == "menu:info")
async def cb_info(callback: CallbackQuery) -> None:
    """Показати інформацію про групу."""
    await callback.message.edit_text(
        text=(
            "📋 <b>Інформація</b>\n\n"
            "Група: <b>Kra4ka</b>\n"
            "Бот створений для управління та автоматизації "
            "завдань всередині групи.\n\n"
            "🤖 Версія бота: <code>1.0.0</code>"
        ),
        reply_markup=get_back_kb(),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  Налаштування
# ──────────────────────────────────────────────

@router.callback_query(F.data == "menu:settings")
async def cb_settings(callback: CallbackQuery) -> None:
    """Показати налаштування."""
    await callback.message.edit_text(
        text=(
            "⚙️ <b>Налаштування</b>\n\n"
            "Тут будуть налаштування бота.\n"
            "Розділ у розробці 🚧"
        ),
        reply_markup=get_back_kb(),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  Допомога
# ──────────────────────────────────────────────

@router.callback_query(F.data == "menu:help")
async def cb_help(callback: CallbackQuery) -> None:
    """Показати довідку."""
    await callback.message.edit_text(
        text=(
            "❓ <b>Допомога</b>\n\n"
            "Доступні команди:\n"
            "/start — запустити бота\n\n"
        ),
        reply_markup=get_back_kb(),
    )
    await callback.answer()
