# Telegram Bot для системы анкет Minecraft-сервера

Production-ready Telegram бот на Python 3.12+ с aiogram 3.x, SQLite, SQLAlchemy, FSM и асинхронной архитектурой.

## Структура проекта

```
bot/
  main.py
  config.py
  database.py
  models.py
  middlewares/
  handlers/
  keyboards/
  states/
  services/
  repositories/
  utils/
  filters/
  data/
  logs/
.env.example
requirements.txt
README.md
```

## Установка

1. Перейдите в папку проекта:

```powershell
cd c:\Users\Maks\Desktop\анкетница
```

2. Создайте виртуальное окружение и активируйте его:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Установите зависимости:

```powershell
python -m pip install -r requirements.txt
```

## Настройка

Скопируйте `.env.example` в `.env` и заполните значения:

```env
BOT_TOKEN=ваш_токен
ADMIN_ID=ваш_telegram_id
CHAT_ID=-1001234567890
SUPPORT_USERNAME=@your_support
DATABASE_NAME=bot_database.sqlite
LOG_LEVEL=INFO
```

## Запуск

```powershell
python bot\main.py
```

## Описание

- `/start` загружает приветствие из `bot/data/greeting.txt`
- `📨 Связаться` использует `SUPPORT_USERNAME` из `config.py`
- `📋 Анкета` показывает пример анкеты из `bot/data/profile_template.txt`
- Пользователь последовательно заполняет каждое поле через FSM
- Обязательные поля: имя, ник Minecraft, возраст
- Необязательное поле: `О себе` (по умолчанию `—`)
- `📄 Предпросмотр анкеты` выводит формат, который отправится администратору
- `✅ Отправить анкету` публикует сообщение в чат с `CHAT_ID`
- Ответ администратора по reply пересылается автору с сохранением типа сообщения
- Логи пишутся в `bot/logs/bot.log`
