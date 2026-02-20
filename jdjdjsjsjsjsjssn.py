
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Вставьте сюда токен вашего бота, полученный у @BotFather
BOT_TOKEN = "8116814156:AAHyT4hVreL2tvDa08fO5hU6dT7-wkDUhA4"

# Список доступных категорий. Добавлена "Android".
CATEGORIES = [
    "Android",
    "iOS",
    "Web",
    "Desktop",
    "Backend",
]

# ----------------------------------------------------------------------
# Логи (опционально)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ----------------------------------------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает /start – приветствие и вывод списка категорий."""
    keyboard = [
        [InlineKeyboardButton(cat, callback_data=f"cat:{cat}")]
        for cat in CATEGORIES
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Привет! Выбери интересующую тебя категорию:",
        reply_markup=reply_markup,
    )

# ----------------------------------------------------------------------
async def category_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает нажатия на кнопки категорий."""
    query = update.callback_query
    await query.answer()  # обязательный ответ, иначе будет таймаут

    # Получаем название категории из callback_data
    _, cat_name = query.data.split(":")
    # Здесь можно добавить любую логику, связанную с выбранной категорией.
    # В примере просто отправляем подтверждение.
    await query.edit_message_text(
        f"Вы выбрали категорию: *{cat_name}*",
        parse_mode="Markdown",
    )

# ----------------------------------------------------------------------
def main() -> None:
    """Запуск бота."""
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Регистрация обработчиков
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(category_handler, pattern=r"^cat:"))

    # Запуск
    logger.info("Бот запущен")
    app.run_polling()

# ----------------------------------------------------------------------
if __name__ == "__main__":
    main()