"""
Пакет обробників (handlers) бота Kra4ka.

===========================================================
  РЕЄСТРАЦІЯ МОДУЛІВ
===========================================================

Кожен модуль-обробник створює власний Router.
Щоб підключити новий модуль:

  1. Створіть файл у handlers/ (наприклад, handlers/my_feature.py)
  2. У файлі створіть router = Router(name="my_feature")
  3. Додайте імпорт та включення роутера в цей __init__.py

Детальніше див. MODULES_GUIDE.md у корені проєкту.
===========================================================
"""

from aiogram import Router

# Імпорт роутерів з модулів
from handlers.start import router as start_router
from handlers.menu import router as menu_router
from handlers.modules import router as modules_router


def register_all_routers(main_router: Router) -> None:
    """
    Зареєструвати всі роутери обробників.
    
    Args:
        main_router: головний роутер диспетчера
    """
    # ⚡ Порядок важливий! Роутери перевіряються зверху вниз.
    # Більш специфічні фільтри — першими.
    main_router.include_routers(
        start_router,
        menu_router,
        modules_router,
        # 👇 Додавайте нові роутери сюди:
        # my_feature_router,
    )
