"""
Пакет клавіатур бота Kra4ka.

Реекспорт основних клавіатур для зручного імпорту:
    from keyboards import get_main_menu_kb
"""

from keyboards.inline import (
    get_main_menu_kb,
    get_back_kb,
    get_confirm_kb,
    build_inline_kb,
)

__all__ = [
    "get_main_menu_kb",
    "get_back_kb",
    "get_confirm_kb",
    "build_inline_kb",
]
