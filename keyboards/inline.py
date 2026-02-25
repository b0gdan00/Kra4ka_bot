"""
Модуль інлайн-клавіатур бота Kra4ka.

Усі клавіатури організовані як фабричні функції,
що повертають InlineKeyboardMarkup.

Callback data використовують формат: "module:action:payload"
Це дозволяє легко фільтрувати натискання в обробниках.
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


# ──────────────────────────────────────────────
#  Головне меню
# ──────────────────────────────────────────────

def get_main_menu_kb() -> InlineKeyboardMarkup:
    """
    Головне меню бота.
    
    Returns:
        InlineKeyboardMarkup: клавіатура головного меню
    """
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(
            text="📋 Інформація",
            callback_data="menu:info",
        ),
    )
    builder.row(
        InlineKeyboardButton(
            text="⚙️ Налаштування",
            callback_data="menu:settings",
        ),
    )
    builder.row(
        InlineKeyboardButton(
            text="🧩 Модулі",
            callback_data="menu:modules",
        ),
    )
    builder.row(
        InlineKeyboardButton(
            text="❓ Допомога",
            callback_data="menu:help",
        ),
    )

    return builder.as_markup()


# ──────────────────────────────────────────────
#  Навігація — кнопка «Назад»
# ──────────────────────────────────────────────

def get_back_kb(callback_data: str = "menu:main") -> InlineKeyboardMarkup:
    """
    Клавіатура з кнопкою «Назад».
    
    Args:
        callback_data: куди повернути користувача (за замовчуванням — головне меню)
        
    Returns:
        InlineKeyboardMarkup: клавіатура з однією кнопкою «Назад»
    """
    builder = InlineKeyboardBuilder()
    
    builder.row(
        InlineKeyboardButton(
            text="◀️ Назад",
            callback_data=callback_data,
        ),
    )

    return builder.as_markup()


# ──────────────────────────────────────────────
#  Підтвердження дії
# ──────────────────────────────────────────────

def get_confirm_kb(
    confirm_data: str,
    cancel_data: str = "menu:main",
) -> InlineKeyboardMarkup:
    """
    Клавіатура підтвердження (Так / Скасувати).
    
    Args:
        confirm_data: callback_data для кнопки «Так»
        cancel_data: callback_data для кнопки «Скасувати»
        
    Returns:
        InlineKeyboardMarkup: клавіатура підтвердження
    """
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(text="✅ Так", callback_data=confirm_data),
        InlineKeyboardButton(text="❌ Скасувати", callback_data=cancel_data),
    )

    return builder.as_markup()


# ──────────────────────────────────────────────
#  Утиліта: побудувати клавіатуру зі списку
# ──────────────────────────────────────────────

def build_inline_kb(
    buttons: list[tuple[str, str]],
    row_width: int = 2,
    back_button: str | None = "menu:main",
) -> InlineKeyboardMarkup:
    """
    Побудувати інлайн-клавіатуру зі списку кнопок.
    
    Args:
        buttons: список кортежів (текст, callback_data)
        row_width: кількість кнопок у ряду
        back_button: callback_data для кнопки «Назад» (None — без неї)
        
    Returns:
        InlineKeyboardMarkup: готова клавіатура
        
    Example:
        >>> kb = build_inline_kb(
        ...     buttons=[
        ...         ("Варіант 1", "my_module:option_1"),
        ...         ("Варіант 2", "my_module:option_2"),
        ...         ("Варіант 3", "my_module:option_3"),
        ...     ],
        ...     row_width=2,
        ...     back_button="menu:main",
        ... )
    """
    builder = InlineKeyboardBuilder()

    for text, data in buttons:
        builder.button(text=text, callback_data=data)

    builder.adjust(row_width)

    if back_button:
        builder.row(
            InlineKeyboardButton(
                text="◀️ Назад",
                callback_data=back_button,
            ),
        )

    return builder.as_markup()
