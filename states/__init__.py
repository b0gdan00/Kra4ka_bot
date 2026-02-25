"""
FSM-стани бота Kra4ka.
"""

from aiogram.fsm.state import State, StatesGroup


class InstallModuleStates(StatesGroup):
    """Стани процесу інсталяції модуля."""
    waiting_for_file = State()  # Очікування .py файлу від користувача
