"""
Пакет бізнес-логіки бота Kra4ka.

Тут розміщуються сервіси, що містять логіку роботи
застосунку, відокремлену від обробників Telegram.

Приклад:

    # services/user_service.py
    from database.models import Database

    class UserService:
        def __init__(self, db: Database):
            self.db = db

        async def get_user_stats(self, user_id: int) -> dict:
            ...
"""
