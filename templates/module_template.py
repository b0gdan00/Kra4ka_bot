"""
═══════════════════════════════════════════════════════════
  ШАБЛОН НОВОГО МОДУЛЯ — Kra4ka Bot
═══════════════════════════════════════════════════════════

  Скопіюйте цей файл у handlers/ та перейменуйте:
    cp templates/module_template.py handlers/my_feature.py

  Потім підключіть модуль — див. MODULES_GUIDE.md
═══════════════════════════════════════════════════════════
"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from keyboards import get_back_kb, build_inline_kb

# ──────────────────────────────────────────────
#  1. Створіть роутер з унікальним ім'ям
# ──────────────────────────────────────────────
router = Router(name="my_feature")  # 👈 Змініть ім'я


# ──────────────────────────────────────────────
#  2. Визначте клавіатури для вашого модуля
# ──────────────────────────────────────────────

def get_my_feature_kb():
    """Клавіатура вашого модуля."""
    return build_inline_kb(
        buttons=[
            ("🔹 Дія 1", "my_feature:action_1"),
            ("🔹 Дія 2", "my_feature:action_2"),
            ("🔹 Дія 3", "my_feature:action_3"),
        ],
        row_width=2,
        back_button="menu:main",  # Кнопка назад у головне меню
    )


# ──────────────────────────────────────────────
#  3. Обробники callback'ів
# ──────────────────────────────────────────────

# Вхід у модуль (натискання з головного меню)
@router.callback_query(F.data == "menu:my_feature")
async def cb_my_feature_entry(callback: CallbackQuery) -> None:
    """Точка входу в модуль."""
    await callback.message.edit_text(
        text=(
            "🔹 <b>Мій модуль</b>\n\n"
            "Опис модуля.\n"
            "Оберіть дію:"
        ),
        reply_markup=get_my_feature_kb(),
    )
    await callback.answer()


@router.callback_query(F.data == "my_feature:action_1")
async def cb_action_1(callback: CallbackQuery) -> None:
    """Обробник дії 1."""
    await callback.message.edit_text(
        text="✅ Дію 1 виконано!",
        reply_markup=get_back_kb("menu:my_feature"),
    )
    await callback.answer()


@router.callback_query(F.data == "my_feature:action_2")
async def cb_action_2(callback: CallbackQuery) -> None:
    """Обробник дії 2."""
    await callback.message.edit_text(
        text="✅ Дію 2 виконано!",
        reply_markup=get_back_kb("menu:my_feature"),
    )
    await callback.answer()


@router.callback_query(F.data == "my_feature:action_3")
async def cb_action_3(callback: CallbackQuery) -> None:
    """Обробник дії 3."""
    await callback.message.edit_text(
        text="✅ Дію 3 виконано!",
        reply_markup=get_back_kb("menu:my_feature"),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  4. (Опціонально) Обробники повідомлень
# ──────────────────────────────────────────────

# Приклад обробника повідомлень у рамках FSM:
#
# from aiogram.fsm.state import State, StatesGroup
#
# class MyFeatureStates(StatesGroup):
#     waiting_for_input = State()
#
# @router.callback_query(F.data == "my_feature:need_input")
# async def cb_need_input(callback: CallbackQuery, state: FSMContext):
#     await state.set_state(MyFeatureStates.waiting_for_input)
#     await callback.message.edit_text("Введіть дані:")
#     await callback.answer()
#
# @router.message(MyFeatureStates.waiting_for_input)
# async def process_input(message: Message, state: FSMContext):
#     user_input = message.text
#     await state.clear()
#     await message.answer(
#         f"Отримано: {user_input}",
#         reply_markup=get_back_kb("menu:my_feature"),
#     )
