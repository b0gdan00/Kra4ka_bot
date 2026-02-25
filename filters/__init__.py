"""
Кастомні фільтри бота Kra4ka.

Фільтри використовуються для перевірки умов перед викликом обробників.
"""

from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery, TelegramObject


class IsAdmin(BaseFilter):
    """
    Фільтр перевірки адміністратора.
    
    Перевіряє, чи є користувач в списку admin_ids з конфігурації.
    
    Використання:
        @router.message(IsAdmin())
        async def admin_handler(message: Message): ...
        
        @router.callback_query(IsAdmin())
        async def admin_callback(callback: CallbackQuery): ...
    """

    async def __call__(self, event: TelegramObject, config) -> bool:
        user = None
        if isinstance(event, Message):
            user = event.from_user
        elif isinstance(event, CallbackQuery):
            user = event.from_user
        
        if user is None:
            return False
        
        return user.id in config.bot.admin_ids
