"""
Допоміжні утиліти бота Kra4ka.
"""

from aiogram.types import User


def mention_user(user: User) -> str:
    """
    Сформувати HTML-згадку користувача.
    
    Args:
        user: об'єкт користувача Telegram
        
    Returns:
        рядок з HTML-посиланням на користувача
    """
    return f'<a href="tg://user?id={user.id}">{user.full_name}</a>'


def truncate_text(text: str, max_length: int = 200) -> str:
    """
    Обрізати текст до вказаної довжини з багатокрапкою.
    
    Args:
        text: вихідний текст
        max_length: максимальна довжина
        
    Returns:
        обрізаний текст
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - 1] + "…"
