"""
Middleware для обмеження частоти запитів (throttling).

Запобігає спаму натискань на кнопки, обмежуючи
кількість запитів від одного користувача.
"""

from typing import Any, Awaitable, Callable, Dict
from datetime import datetime, timedelta

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject


class ThrottlingMiddleware(BaseMiddleware):
    """
    Middleware для анти-спаму.
    
    Обмежує частоту обробки подій від одного користувача.
    
    Args:
        rate_limit: мінімальний інтервал між запитами (у секундах)
    """

    def __init__(self, rate_limit: float = 0.5) -> None:
        self.rate_limit = rate_limit
        self._cache: Dict[int, datetime] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        # Визначаємо користувача
        user = None
        if isinstance(event, Message):
            user = event.from_user
        elif isinstance(event, CallbackQuery):
            user = event.from_user

        if user is not None:
            user_id = user.id
            now = datetime.now()
            last_time = self._cache.get(user_id)

            if last_time and (now - last_time) < timedelta(seconds=self.rate_limit):
                # Занадто часті запити — ігноруємо
                if isinstance(event, CallbackQuery):
                    await event.answer("⏳ Не так швидко!", show_alert=False)
                return  # Не викликаємо наступний обробник

            self._cache[user_id] = now

        return await handler(event, data)
