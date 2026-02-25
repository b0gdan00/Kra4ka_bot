"""
Моделі бази даних та управління підключенням.

Використовує aiosqlite для асинхронної роботи з SQLite.
"""

import aiosqlite
from pathlib import Path


class Database:
    """
    Асинхронний менеджер бази даних SQLite.
    
    Використання:
        db = Database("database/kra4ka.db")
        await db.connect()
        ...
        await db.close()
    """

    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self.connection: aiosqlite.Connection | None = None

    async def connect(self) -> None:
        """Створити підключення до бази даних та ініціалізувати таблиці."""
        # Створюємо директорію, якщо не існує
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        self.connection = await aiosqlite.connect(self.db_path)
        self.connection.row_factory = aiosqlite.Row
        await self._create_tables()

    async def close(self) -> None:
        """Закрити підключення до бази даних."""
        if self.connection:
            await self.connection.close()

    async def _create_tables(self) -> None:
        """Створити необхідні таблиці, якщо вони не існують."""
        await self.connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id     INTEGER PRIMARY KEY,
                username    TEXT,
                full_name   TEXT,
                joined_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await self.connection.commit()

    # ──────────────────────────────────────────
    #  Користувачі
    # ──────────────────────────────────────────

    async def add_user(
        self,
        user_id: int,
        username: str | None,
        full_name: str,
    ) -> None:
        """
        Додати або оновити користувача.
        
        Args:
            user_id: Telegram ID користувача
            username: username користувача (може бути None)
            full_name: повне ім'я користувача
        """
        await self.connection.execute(
            """
            INSERT INTO users (user_id, username, full_name)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                username = excluded.username,
                full_name = excluded.full_name
            """,
            (user_id, username, full_name),
        )
        await self.connection.commit()

    async def get_user(self, user_id: int) -> dict | None:
        """
        Отримати дані користувача.
        
        Args:
            user_id: Telegram ID користувача
            
        Returns:
            dict з даними користувача або None
        """
        cursor = await self.connection.execute(
            "SELECT * FROM users WHERE user_id = ?",
            (user_id,),
        )
        row = await cursor.fetchone()
        return dict(row) if row else None

    async def get_all_users(self) -> list[dict]:
        """
        Отримати список усіх користувачів.
        
        Returns:
            список словників з даними користувачів
        """
        cursor = await self.connection.execute("SELECT * FROM users")
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]
