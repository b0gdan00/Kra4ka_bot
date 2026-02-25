"""
Конфігурація бота Kra4ka.

Завантажує налаштування зі змінних оточення (.env файл).
"""

from dataclasses import dataclass
from os import getenv

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class BotConfig:
    """Налаштування бота."""
    token: str
    admin_ids: list[int]


@dataclass(frozen=True)
class DatabaseConfig:
    """Налаштування бази даних."""
    path: str = "database/kra4ka.db"


@dataclass(frozen=True)
class Config:
    """Головний конфігураційний клас."""
    bot: BotConfig
    db: DatabaseConfig


def load_config() -> Config:
    """
    Завантажити конфігурацію зі змінних оточення.
    
    Returns:
        Config: об'єкт конфігурації
        
    Raises:
        ValueError: якщо BOT_TOKEN не задано
    """
    token = getenv("BOT_TOKEN")
    if not token:
        raise ValueError(
            "❌ BOT_TOKEN не задано! "
            "Створіть файл .env та додайте BOT_TOKEN=ваш_токен"
        )

    admin_ids_raw = getenv("ADMIN_IDS", "")
    admin_ids = [
        int(id_.strip()) 
        for id_ in admin_ids_raw.split(",") 
        if id_.strip().isdigit()
    ]

    return Config(
        bot=BotConfig(
            token=token,
            admin_ids=admin_ids,
        ),
        db=DatabaseConfig(
            path=getenv("DB_PATH", "database/kra4ka.db"),
        ),
    )
