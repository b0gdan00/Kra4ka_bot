# 🤖 Kra4ka Bot

Telegram-бот для групи **Kra4ka**, побудований на [aiogram 3.x](https://docs.aiogram.dev/).

## 📁 Структура проєкту

```
Kra4ka/
├── bot.py                     # 🚀 Точка входу
├── config.py                  # ⚙️ Конфігурація
├── .env.example               # 📝 Приклад змінних оточення
├── requirements.txt           # 📦 Залежності
│
├── handlers/                  # 📨 Обробники (модулі)
│   ├── __init__.py            #     Реєстр роутерів
│   ├── start.py               #     Команда /start
│   └── menu.py                #     Головне меню
│
├── keyboards/                 # ⌨️ Клавіатури
│   ├── __init__.py
│   └── inline.py              #     Інлайн-клавіатури
│
├── middlewares/                # 🛡️ Middleware
│   ├── __init__.py
│   └── throttling.py          #     Анти-спам
│
├── filters/                   # 🔍 Кастомні фільтри
│   └── __init__.py
│
├── states/                    # 🔄 FSM-стани
│   └── __init__.py
│
├── services/                  # 💼 Бізнес-логіка
│   └── __init__.py
│
├── database/                  # 🗃️ База даних
│   ├── __init__.py
│   └── models.py              #     Моделі та підключення
│
├── utils/                     # 🔧 Утиліти
│   ├── __init__.py
│   └── helpers.py
│
└── templates/                 # 📄 Шаблони
    └── module_template.py     #     Шаблон нового модуля
```

## 🚀 Швидкий старт

### 1. Створення віртуального оточення

```bash
# Створити віртуальне оточення
python -m venv venv

# Активувати (Windows)
venv\Scripts\activate

# Активувати (Linux/Mac)
source venv/bin/activate
```

### 2. Встановлення залежностей

```bash
pip install -r requirements.txt
```

### 3. Налаштування

```bash
# Скопіювати шаблон конфігурації
cp .env.example .env

# Відредагувати .env — вказати BOT_TOKEN
```

Отримайте токен у [@BotFather](https://t.me/BotFather) в Telegram.

### 4. Запуск

```bash
python bot.py
```

## 🧩 Додавання нового модуля

Детальна інструкція — у файлі **[MODULES_GUIDE.md](MODULES_GUIDE.md)**.

Короткий чекліст:

1. Скопіювати `templates/module_template.py` → `handlers/my_feature.py`
2. Перейменувати роутер та callback_data
3. Додати кнопку в головне меню (`keyboards/inline.py`)
4. Зареєструвати роутер у `handlers/__init__.py`

## 🏗️ Архітектура

### Потік обробки

```
Telegram API
    │
    ▼
  Bot (aiogram)
    │
    ▼
  Dispatcher
    │
    ├─ Middleware (throttling, logging, ...)
    │
    ▼
  Router ──► Handler (start, menu, my_feature, ...)
    │              │
    │              ├─ Keyboards (інлайн кнопки)
    │              ├─ States (FSM для діалогів)
    │              ├─ Services (бізнес-логіка)
    │              └─ Database (зберігання даних)
    │
    ▼
  Відповідь користувачу
```

### Callback Data Convention

Усі `callback_data` слідують формату:

```
module:action[:payload]
```

Приклади:

- `menu:main` — повернутися в головне меню
- `menu:info` — відкрити розділ інформації
- `poll:vote:42` — голосування з ID 42

## 📦 Залежності

| Пакет         | Версія | Призначення                    |
| ------------- | ------ | ------------------------------ |
| aiogram       | 3.15.0 | Telegram Bot Framework         |
| python-dotenv | 1.1.0  | Завантаження .env конфігурації |
| aiosqlite     | 0.21.0 | Асинхронний SQLite             |

## 📝 Ліцензія

Проєкт створений для внутрішнього використання групою Kra4ka.
