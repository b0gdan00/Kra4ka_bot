# 📚 Посібник зі створення модулів — Kra4ka Bot

## Зміст

1. [Що таке модуль](#що-таке-модуль)
2. [Структура модуля](#структура-модуля)
3. [Покрокове створення модуля](#покрокове-створення-модуля)
4. [Callback Data — угода про іменування](#callback-data--угода-про-іменування)
5. [Робота з клавіатурами](#робота-з-клавіатурами)
6. [Робота з FSM (діалоги)](#робота-з-fsm-діалоги)
7. [Робота з базою даних](#робота-з-базою-даних)
8. [Приклади готових модулів](#приклади-готових-модулів)
9. [Чекліст перед комітом](#чекліст-перед-комітом)

---

## Що таке модуль

**Модуль** — це файл у директорії `handlers/`, який містить:

- Власний `Router` (з aiogram)
- Обробники callback-запитів та/або повідомлень
- (Опціонально) Свої клавіатури, стани FSM та сервісну логіку

Кожен модуль — це **незалежний функціональний блок** бота.
Модулі можна додавати, видаляти та змінювати, не зачіпаючи інші частини системи.

---

## Структура модуля

Мінімальний модуль складається з **одного файлу**:

```
handlers/
└── my_feature.py      # Один файл — один модуль
```

Для складних модулів можна створити **пакет**:

```
handlers/
└── polls/             # Модуль як пакет (директорія)
    ├── __init__.py    # Експорт роутера
    ├── handlers.py    # Обробники
    ├── keyboards.py   # Клавіатури
    └── states.py      # FSM-стани
```

---

## Покрокове створення модуля

### Крок 1: Створити файл обробника

Скопіюйте шаблон:

```bash
cp templates/module_template.py handlers/polls.py
```

### Крок 2: Налаштувати роутер

Відкрийте `handlers/polls.py` та змініть ім'я роутера:

```python
from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards import get_back_kb, build_inline_kb

router = Router(name="polls")  # ← Унікальне ім'я
```

### Крок 3: Створити клавіатуру модуля

```python
def get_polls_kb():
    """Клавіатура модуля голосувань."""
    return build_inline_kb(
        buttons=[
            ("📊 Створити голосування", "polls:create"),
            ("📋 Мої голосування", "polls:my_list"),
            ("📈 Результати", "polls:results"),
        ],
        row_width=1,
        back_button="menu:main",
    )
```

### Крок 4: Додати обробники

```python
@router.callback_query(F.data == "menu:polls")
async def cb_polls_entry(callback: CallbackQuery) -> None:
    """Точка входу в модуль голосувань."""
    await callback.message.edit_text(
        text=(
            "📊 <b>Голосування</b>\n\n"
            "Створюйте голосування для групи!"
        ),
        reply_markup=get_polls_kb(),
    )
    await callback.answer()


@router.callback_query(F.data == "polls:create")
async def cb_create_poll(callback: CallbackQuery) -> None:
    """Створити нове голосування."""
    await callback.message.edit_text(
        text="🆕 Створення голосування...\n(у розробці)",
        reply_markup=get_back_kb("menu:polls"),
    )
    await callback.answer()
```

### Крок 5: Додати кнопку в головне меню

Відкрийте `keyboards/inline.py` та додайте кнопку в `get_main_menu_kb()`:

```python
def get_main_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(text="📋 Інформація", callback_data="menu:info"),
    )
    builder.row(
        InlineKeyboardButton(text="⚙️ Налаштування", callback_data="menu:settings"),
    )
    # ✅ Нова кнопка для модуля голосувань
    builder.row(
        InlineKeyboardButton(text="📊 Голосування", callback_data="menu:polls"),
    )
    builder.row(
        InlineKeyboardButton(text="❓ Допомога", callback_data="menu:help"),
    )

    return builder.as_markup()
```

### Крок 6: Зареєструвати роутер

Відкрийте `handlers/__init__.py` та додайте імпорт і реєстрацію:

```python
from handlers.start import router as start_router
from handlers.menu import router as menu_router
from handlers.polls import router as polls_router  # ← Новий імпорт


def register_all_routers(main_router: Router) -> None:
    main_router.include_routers(
        start_router,
        menu_router,
        polls_router,  # ← Реєстрація
    )
```

### ✅ Готово!

Перезапустіть бота — новий модуль доступний через головне меню.

---

## Callback Data — угода про іменування

### Формат

```
модуль:дія[:дані]
```

### Правила

| Правило             | Приклад                     | Опис                           |
| ------------------- | --------------------------- | ------------------------------ |
| Навігація в модуль  | `menu:polls`                | Точка входу через головне меню |
| Дія в модулі        | `polls:create`              | Дія всередині модуля           |
| Дія з даними        | `polls:vote:42`             | Дія з ID/payload               |
| Повернення в модуль | `get_back_kb("menu:polls")` | Кнопка «Назад»                 |
| Повернення в меню   | `get_back_kb("menu:main")`  | Кнопка «Назад» у головне меню  |

### Фільтрація

```python
# Точний збіг
@router.callback_query(F.data == "polls:create")

# За префіксом (якщо є payload)
@router.callback_query(F.data.startswith("polls:vote:"))
async def cb_vote(callback: CallbackQuery):
    poll_id = callback.data.split(":")[-1]  # Витягуємо ID
```

---

## Робота з клавіатурами

### Утиліта `build_inline_kb`

Швидкий спосіб створити клавіатуру зі списку кнопок:

```python
from keyboards import build_inline_kb

kb = build_inline_kb(
    buttons=[
        ("Кнопка 1", "module:action_1"),
        ("Кнопка 2", "module:action_2"),
        ("Кнопка 3", "module:action_3"),
        ("Кнопка 4", "module:action_4"),
    ],
    row_width=2,              # По 2 кнопки у ряду
    back_button="menu:main",  # Додати кнопку «Назад»
)
```

Результат:

```
┌──────────┬──────────┐
│ Кнопка 1 │ Кнопка 2 │
├──────────┼──────────┤
│ Кнопка 3 │ Кнопка 4 │
├──────────┴──────────┤
│     ◀️ Назад        │
└─────────────────────┘
```

### Підтвердження дії

```python
from keyboards import get_confirm_kb

kb = get_confirm_kb(
    confirm_data="polls:delete:42",
    cancel_data="menu:polls",
)
```

```
┌───────┬────────────┐
│ ✅ Так │ ❌ Скасувати│
└───────┴────────────┘
```

---

## Робота з FSM (діалоги)

FSM використовується для багатокрокових діалогів, коли користувач має
ввести дані в кілька етапів.

### Крок 1: Визначити стани

Створіть файл `states/poll_states.py`:

```python
from aiogram.fsm.state import State, StatesGroup


class CreatePollStates(StatesGroup):
    """Стани створення голосування."""
    waiting_for_question = State()    # Очікування питання
    waiting_for_options = State()     # Очікування варіантів
    confirm = State()                 # Підтвердження
```

### Крок 2: Використати в обробнику

```python
from aiogram.fsm.context import FSMContext
from states.poll_states import CreatePollStates


@router.callback_query(F.data == "polls:create")
async def cb_start_create(callback: CallbackQuery, state: FSMContext):
    """Почати створення голосування."""
    await state.set_state(CreatePollStates.waiting_for_question)
    await callback.message.edit_text(
        "📝 Введіть питання для голосування:"
    )
    await callback.answer()


@router.message(CreatePollStates.waiting_for_question)
async def process_question(message: Message, state: FSMContext):
    """Отримати питання та запросити варіанти."""
    await state.update_data(question=message.text)
    await state.set_state(CreatePollStates.waiting_for_options)
    await message.answer(
        "📋 Введіть варіанти відповідей (кожен з нового рядка):"
    )


@router.message(CreatePollStates.waiting_for_options)
async def process_options(message: Message, state: FSMContext):
    """Отримати варіанти та показати підтвердження."""
    options = message.text.strip().split("\n")
    data = await state.get_data()

    await state.update_data(options=options)
    await state.set_state(CreatePollStates.confirm)

    options_text = "\n".join(f"  • {opt}" for opt in options)
    await message.answer(
        f"📊 <b>Підтвердіть голосування:</b>\n\n"
        f"Питання: {data['question']}\n"
        f"Варіанти:\n{options_text}",
        reply_markup=get_confirm_kb(
            confirm_data="polls:confirm_create",
            cancel_data="polls:cancel_create",
        ),
    )


@router.callback_query(
    CreatePollStates.confirm,
    F.data == "polls:confirm_create",
)
async def cb_confirm_create(callback: CallbackQuery, state: FSMContext):
    """Підтвердити створення голосування."""
    data = await state.get_data()
    await state.clear()  # Очищаємо FSM

    # Тут збереження в БД...

    await callback.message.edit_text(
        "✅ Голосування створено!",
        reply_markup=get_back_kb("menu:polls"),
    )
    await callback.answer()
```

### ⚠️ Важливо: скасування FSM

Завжди передбачайте можливість скасування:

```python
@router.callback_query(F.data == "polls:cancel_create")
async def cb_cancel_create(callback: CallbackQuery, state: FSMContext):
    """Скасувати створення голосування."""
    await state.clear()  # Обов'язково очищаємо стан!
    await callback.message.edit_text(
        "❌ Створення скасовано.",
        reply_markup=get_back_kb("menu:polls"),
    )
    await callback.answer()
```

---

## Робота з базою даних

База даних доступна через `dp["db"]` — вона автоматично передається
в обробники як іменований аргумент.

### Доступ із обробника

```python
from database import Database


@router.callback_query(F.data == "polls:my_list")
async def cb_my_polls(callback: CallbackQuery, db: Database) -> None:
    """Показати голосування користувача."""
    # db доступний як аргумент завдяки dp["db"] = db у bot.py
    user = await db.get_user(callback.from_user.id)
    ...
```

### Додавання нових таблиць

Відкрийте `database/models.py` та додайте в `_create_tables()`:

```python
async def _create_tables(self) -> None:
    await self.connection.execute("""
        CREATE TABLE IF NOT EXISTS users (...)
    """)

    # Нова таблиця для голосувань
    await self.connection.execute("""
        CREATE TABLE IF NOT EXISTS polls (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            creator_id  INTEGER NOT NULL,
            question    TEXT NOT NULL,
            created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (creator_id) REFERENCES users(user_id)
        )
    """)

    await self.connection.commit()
```

Додайте методи для роботи з даними:

```python
async def create_poll(self, creator_id: int, question: str) -> int:
    """Створити голосування та повернути його ID."""
    cursor = await self.connection.execute(
        "INSERT INTO polls (creator_id, question) VALUES (?, ?)",
        (creator_id, question),
    )
    await self.connection.commit()
    return cursor.lastrowid
```

---

## Приклади готових модулів

### Простий модуль (тільки кнопки)

Файл: `handlers/rules.py`

```python
"""Модуль правил групи."""

from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards import get_back_kb

router = Router(name="rules")


@router.callback_query(F.data == "menu:rules")
async def cb_rules(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        text=(
            "📜 <b>Правила групи Kra4ka</b>\n\n"
            "1. Поважай учасників\n"
            "2. Не спамь\n"
            "3. Не роби рекламу\n"
        ),
        reply_markup=get_back_kb(),
    )
    await callback.answer()
```

### Модуль з динамічними даними

Файл: `handlers/members.py`

```python
"""Модуль учасників групи."""

from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards import get_back_kb, build_inline_kb
from database import Database

router = Router(name="members")


@router.callback_query(F.data == "menu:members")
async def cb_members(callback: CallbackQuery, db: Database) -> None:
    users = await db.get_all_users()

    if not users:
        text = "👥 Поки немає зареєстрованих учасників."
    else:
        members_list = "\n".join(
            f"  • {u['full_name']} (@{u['username'] or '—'})"
            for u in users
        )
        text = f"👥 <b>Учасники ({len(users)})</b>\n\n{members_list}"

    await callback.message.edit_text(
        text=text,
        reply_markup=get_back_kb(),
    )
    await callback.answer()
```

---

## Чекліст перед комітом

Використовуйте цей чекліст при створенні нового модуля:

- [ ] Файл створено в `handlers/`
- [ ] Роутер має унікальне ім'я: `Router(name="...")`
- [ ] Callback data слідують формату: `модуль:дія[:дані]`
- [ ] Кнопку додано в головне меню (`keyboards/inline.py`)
- [ ] Роутер зареєстровано в `handlers/__init__.py`
- [ ] Усі `callback.answer()` викликаються в обробниках
- [ ] Кнопка «Назад» присутня на всіх екранах
- [ ] FSM-стани мають обробник скасування
- [ ] Код містить docstring'и
- [ ] Бот запускається без помилок

---

## Візуалізація навігації

```
/start
  │
  ▼
┌─────────────────────────┐
│     🏠 Головне меню      │
│                         │
│  📋 Інформація          │──► Інфо + ◀️ Назад
│  ⚙️ Налаштування        │──► Налаштування + ◀️ Назад
│  📊 Голосування         │──► Підменю голосувань
│  ❓ Допомога            │──► Довідка + ◀️ Назад
│                         │
└─────────────────────────┘
          ▲
          │ ◀️ Назад
          │
┌─────────────────────────┐
│   📊 Модуль голосувань   │
│                         │
│  📊 Створити            │──► FSM: питання → варіанти → підтвердження
│  📋 Мої голосування     │──► Список з даними з БД
│  📈 Результати          │──► Результати голосувань
│  ◀️ Назад               │──► Головне меню
│                         │
└─────────────────────────┘
```

---

_Питання? Дивіться шаблон: `templates/module_template.py`_
