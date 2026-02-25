"""
Kra4ka Bot — Точка входу.

Запуск:
    python bot.py
"""

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import load_config
from handlers import register_all_routers
from middlewares import ThrottlingMiddleware
from database import Database


async def main() -> None:
    """Ініціалізація та запуск бота."""
    
    # ── Логування ────────────────────────────
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-7s | %(name)s — %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stdout,
    )
    logger = logging.getLogger(__name__)

    # ── Конфігурація ─────────────────────────
    config = load_config()

    # ── База даних ───────────────────────────
    db = Database(config.db.path)
    await db.connect()
    logger.info("✅ Базу даних підключено: %s", config.db.path)

    # ── Бот і диспетчер ──────────────────────
    bot = Bot(
        token=config.bot.token,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML,
        ),
    )
    dp = Dispatcher()

    # ── Middleware ────────────────────────────
    dp.message.middleware(ThrottlingMiddleware(rate_limit=0.5))
    dp.callback_query.middleware(ThrottlingMiddleware(rate_limit=0.3))

    # ── Роутери ──────────────────────────────
    register_all_routers(dp)
    logger.info("✅ Усі роутери зареєстровано")

    # ── Передача залежностей в обробники ─────
    # Доступні через аргумент функції: async def handler(msg, db=db)
    dp["db"] = db
    dp["config"] = config

    # ── Запуск ───────────────────────────────
    logger.info("🚀 Бот Kra4ka запускається...")
    try:
        await dp.start_polling(bot)
    finally:
        await db.close()
        await bot.session.close()
        logger.info("👋 Бот зупинено")


if __name__ == "__main__":
    asyncio.run(main())
