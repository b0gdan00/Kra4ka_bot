"""
Модуль управління модулями бота.

Функціональність:
- 📥 Завантажити шаблон модуля
- 📦 Інсталювати модуль з .py файлу
- 📖 Інструкція (посилання на GitHub)

⚠️ Інсталяція модулів доступна тільки адміністраторам.
"""

import os
import re
import sys
import shutil
import asyncio
from pathlib import Path

from aiogram import Router, F, Bot
from aiogram.types import (
    CallbackQuery,
    Message,
    FSInputFile,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.context import FSMContext

from keyboards import get_back_kb
from filters import IsAdmin
from states import InstallModuleStates

router = Router(name="modules")

# Шляхи
BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = BASE_DIR / "templates" / "module_template.py"
HANDLERS_DIR = BASE_DIR / "handlers"
HANDLERS_INIT = HANDLERS_DIR / "__init__.py"
TEMP_DIR = BASE_DIR / "temp"

# URL інструкції
GUIDE_URL = "https://github.com/b0gdan00/Kra4ka_bot/blob/main/MODULES_GUIDE.md"


# ──────────────────────────────────────────────
#  Клавіатура модуля
# ──────────────────────────────────────────────

def get_modules_kb() -> InlineKeyboardMarkup:
    """Клавіатура управління модулями."""
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(
            text="📥 Завантажити шаблон",
            callback_data="modules:template",
        ),
    )
    builder.row(
        InlineKeyboardButton(
            text="📦 Інсталювати модуль",
            callback_data="modules:install",
        ),
    )
    builder.row(
        InlineKeyboardButton(
            text="📖 Інструкція",
            url=GUIDE_URL,
        ),
    )
    builder.row(
        InlineKeyboardButton(
            text="◀️ Назад",
            callback_data="menu:main",
        ),
    )

    return builder.as_markup()


def get_cancel_install_kb() -> InlineKeyboardMarkup:
    """Кнопка скасування інсталяції."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(
            text="❌ Скасувати",
            callback_data="modules:cancel_install",
        ),
    )
    return builder.as_markup()


# ──────────────────────────────────────────────
#  Точка входу
# ──────────────────────────────────────────────

@router.callback_query(F.data == "menu:modules")
async def cb_modules_entry(callback: CallbackQuery) -> None:
    """Відкрити меню управління модулями."""
    await callback.message.edit_text(
        text=(
            "🧩 <b>Управління модулями</b>\n\n"
            "📥 <b>Завантажити шаблон</b> — отримати файл-шаблон "
            "для створення нового модуля\n\n"
            "📦 <b>Інсталювати модуль</b> — надіслати <code>.py</code> файл "
            "з готовим модулем для автоматичної інсталяції\n\n"
            "📖 <b>Інструкція</b> — детальний посібник зі створення "
            "модулів на GitHub"
        ),
        reply_markup=get_modules_kb(),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  Завантажити шаблон
# ──────────────────────────────────────────────

@router.callback_query(F.data == "modules:template")
async def cb_download_template(callback: CallbackQuery) -> None:
    """Надіслати файл шаблону модуля."""
    if not TEMPLATE_PATH.exists():
        await callback.answer("❌ Файл шаблону не знайдено!", show_alert=True)
        return

    file = FSInputFile(TEMPLATE_PATH, filename="module_template.py")
    await callback.message.answer_document(
        document=file,
        caption=(
            "📄 <b>Шаблон нового модуля</b>\n\n"
            "1. Скопіюйте цей файл\n"
            "2. Перейменуйте (наприклад, <code>my_feature.py</code>)\n"
            "3. Змініть роутер та callback_data\n"
            "4. Додайте свою логіку\n"
            "5. Надішліть файл через «📦 Інсталювати модуль»\n\n"
            "📖 Детальніше — у "
            f'<a href="{GUIDE_URL}">інструкції</a>'
        ),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  Інсталювати модуль — старт
# ──────────────────────────────────────────────

@router.callback_query(F.data == "modules:install", IsAdmin())
async def cb_start_install(callback: CallbackQuery, state: FSMContext) -> None:
    """Почати процес інсталяції модуля (тільки адміни)."""
    await state.set_state(InstallModuleStates.waiting_for_file)
    await callback.message.edit_text(
        text=(
            "📦 <b>Інсталяція модуля</b>\n\n"
            "Надішліть <code>.py</code> файл модуля.\n\n"
            "📋 <b>Вимоги:</b>\n"
            "• Файл має містити <code>router = Router(...)</code>\n"
            "• Ім'я роутера має бути унікальним\n"
            "• Файл не повинен конфліктувати з існуючими\n\n"
            "⏳ Очікую файл..."
        ),
        reply_markup=get_cancel_install_kb(),
    )
    await callback.answer()


@router.callback_query(F.data == "modules:install")
async def cb_install_not_admin(callback: CallbackQuery) -> None:
    """Відмова для не-адмінів."""
    await callback.answer(
        "🔒 Інсталяція модулів доступна тільки адміністраторам!",
        show_alert=True,
    )


# ──────────────────────────────────────────────
#  Скасування інсталяції
# ──────────────────────────────────────────────

@router.callback_query(F.data == "modules:cancel_install")
async def cb_cancel_install(callback: CallbackQuery, state: FSMContext) -> None:
    """Скасувати інсталяцію модуля."""
    await state.clear()
    await callback.message.edit_text(
        text="❌ Інсталяцію скасовано.",
        reply_markup=get_back_kb("menu:modules"),
    )
    await callback.answer()


# ──────────────────────────────────────────────
#  Отримання .py файлу
# ──────────────────────────────────────────────

@router.message(InstallModuleStates.waiting_for_file, F.document)
async def process_py_file(message: Message, state: FSMContext, bot: Bot) -> None:
    """Обробити надісланий .py файл модуля."""
    document = message.document

    # Перевірка: це .py?
    if not document.file_name.endswith(".py"):
        await message.answer(
            "⚠️ Будь ласка, надішліть <b>.py</b> файл модуля.",
            reply_markup=get_cancel_install_kb(),
        )
        return

    # Перевірка розміру (макс. 1 МБ)
    if document.file_size > 1 * 1024 * 1024:
        await message.answer(
            "⚠️ Файл занадто великий! Максимум: <b>1 МБ</b>",
            reply_markup=get_cancel_install_kb(),
        )
        return

    status_msg = await message.answer("⏳ Завантажую та перевіряю файл...")

    # Створюємо тимчасову директорію
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    temp_file = TEMP_DIR / document.file_name

    try:
        # Завантажуємо файл
        await bot.download(document, destination=temp_file)

        # Верифікація та інсталяція
        result = await _verify_and_install(temp_file)

        if result["success"]:
            await state.clear()
            await status_msg.edit_text(
                text=(
                    "✅ <b>Модуль успішно інстальовано!</b>\n\n"
                    f"📁 Файл: <code>{document.file_name}</code>\n"
                    f"🔌 Роутер: <code>{result['router_name']}</code>\n\n"
                    "🔄 Перезапуск бота через 2 секунди..."
                ),
            )
            await asyncio.sleep(2)
            _restart_bot()
        else:
            await status_msg.edit_text(
                text=(
                    f"❌ <b>Помилка верифікації</b>\n\n"
                    f"{result['error']}"
                ),
                reply_markup=get_cancel_install_kb(),
            )

    except Exception as e:
        await status_msg.edit_text(
            text=f"❌ Помилка: <code>{e}</code>",
            reply_markup=get_cancel_install_kb(),
        )
    finally:
        # Чистимо тимчасові файли
        if TEMP_DIR.exists():
            shutil.rmtree(TEMP_DIR, ignore_errors=True)


@router.message(InstallModuleStates.waiting_for_file)
async def process_not_file(message: Message) -> None:
    """Якщо надіслано не документ."""
    await message.answer(
        "⚠️ Надішліть <b>.py</b> файл як документ.",
        reply_markup=get_cancel_install_kb(),
    )


# ──────────────────────────────────────────────
#  Верифікація та інсталяція
# ──────────────────────────────────────────────

async def _verify_and_install(py_file: Path) -> dict:
    """
    Верифікувати .py файл та інсталювати модуль.
    
    Перевірки:
    1. Файл містить router = Router(...)
    2. Ім'я роутера унікальне
    3. Файл не перезаписує існуючі модулі
    
    Returns:
        dict з ключами: success, error, router_name
    """
    # Читаємо вміст
    try:
        content = py_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return {
            "success": False,
            "error": "🔍 Не вдалося прочитати файл — перевірте кодування (UTF-8).",
        }

    # Шукаємо router = Router(name="...")
    match = re.search(
        r'router\s*=\s*Router\s*\(\s*name\s*=\s*["\'](\w+)["\']\s*\)',
        content,
    )
    if not match:
        return {
            "success": False,
            "error": (
                "🔍 Не знайдено роутер у файлі.\n\n"
                "Файл модуля повинен містити:\n"
                "<code>router = Router(name=\"my_module\")</code>"
            ),
        }

    router_name = match.group(1)

    # Перевірка унікальності імені роутера
    existing_init = HANDLERS_INIT.read_text(encoding="utf-8")
    if f'"{router_name}"' in existing_init or f"'{router_name}'" in existing_init:
        return {
            "success": False,
            "error": f"⚠️ Роутер з ім'ям <code>{router_name}</code> вже існує!",
        }

    # Перевірка, чи файл не перезапише існуючий
    target_path = HANDLERS_DIR / py_file.name
    if target_path.exists():
        return {
            "success": False,
            "error": (
                f"⚠️ Файл <code>handlers/{py_file.name}</code> вже існує!\n"
                "Перейменуйте файл модуля."
            ),
        }

    # ── Все перевірки пройдено — інсталяція ──

    # Копіюємо файл в handlers/
    shutil.copy2(py_file, target_path)

    # Оновлюємо handlers/__init__.py
    module_name = py_file.stem  # ім'я файлу без .py
    _update_handlers_init(module_name, router_name)

    return {
        "success": True,
        "router_name": router_name,
    }


def _update_handlers_init(module_name: str, router_name: str) -> None:
    """
    Оновити handlers/__init__.py — додати імпорт та реєстрацію роутера.
    """
    content = HANDLERS_INIT.read_text(encoding="utf-8")

    # Додаємо імпорт після останнього існуючого імпорту роутера
    import_line = f"from handlers.{module_name} import router as {router_name}_router"

    # Знаходимо останній рядок імпорту роутера
    import_pattern = r"(from handlers\.\w+ import router as \w+_router)"
    imports = list(re.finditer(import_pattern, content))

    if imports:
        last_import = imports[-1]
        insert_pos = last_import.end()
        content = (
            content[:insert_pos]
            + f"\n{import_line}"
            + content[insert_pos:]
        )

    # Додаємо реєстрацію в include_routers()
    marker = "# 👇 Додавайте нові роутери сюди:"
    if marker in content:
        content = content.replace(
            marker,
            f"{router_name}_router,\n        {marker}",
        )
    else:
        content = content.replace(
            "    )\n",
            f"        {router_name}_router,\n    )\n",
            1,
        )

    HANDLERS_INIT.write_text(content, encoding="utf-8")


# ──────────────────────────────────────────────
#  Перезапуск бота
# ──────────────────────────────────────────────

def _restart_bot() -> None:
    """Перезапустити процес бота."""
    python = sys.executable
    os.execv(python, [python] + sys.argv)
