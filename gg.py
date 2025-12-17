import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters

# Настройка
logging.basicConfig(level=logging.INFO)

# === НАСТРОЙТЕ ЭТИ ДВЕ ПЕРЕМЕННЫЕ ===
BOT_TOKEN = "8588601117:AAEjdbkMD2PUquAQ_1X0D6WNc0GtGE8mjvg"  # Тот же, что в simple_bot.py
OWNER_ID = 8019189519  # Вставьте СЮДА ваш user_id из команды /id (цифры)

# Переменная для проверки
owner_id_set = OWNER_ID != 0


# Команда /start
async def start(update, context):
    user = update.effective_user

    if not owner_id_set:
        # Если OWNER_ID не установлен
        await update.message.reply_text(
            f"👋 Привет! Я бот.\n"
            f"Ваш ID: `{user.id}`\n\n"
            "Владелец еще не настроил пересылку.\n"
            "Напишите /id чтобы узнать свой user_id",
            parse_mode='Markdown'
        )
    else:
        # Если OWNER_ID установлен
        await update.message.reply_text(
            f"👋 Привет, {user.first_name}!\n\n"
            "Отправь мне сообшение и я отправлю в канал"
            "будут пересланы моему создателю."
        )

        # Уведомляем владельца (только если это не сам владелец)
        if user.id != OWNER_ID:
            try:
                await context.bot.send_message(
                    chat_id=OWNER_ID,
                    text=f"🆕 Пользователь написал /start:\n"
                         f"Имя: {user.first_name}\n"
                         f"ID: {user.id}"
                )
            except Exception as e:
                print(f"Не удалось уведомить владельца: {e}")


# Команда /id
async def id_command(update, context):
    user = update.effective_user

    if owner_id_set:
        text = (
            f"📱 **Ваши данные:**\n"
            f"• Ваш user_id: `{user.id}`\n"
            f"• ID владельца: `{OWNER_ID}`\n\n"
            "Ваши сообщения пересылаются владельцу."
        )
    else:
        text = (
            f"📱 **Ваш user_id:** `{user.id}`\n\n"
            "Скопируйте эти цифры и вставьте в код вместо `OWNER_ID = 0`\n"
            "Затем перезапустите бота."
        )

    await update.message.reply_text(text, parse_mode='Markdown')


# Обработка текстовых сообщений
async def handle_text(update, context):
    user = update.effective_user
    text = update.message.text

    if not owner_id_set:
        # Если пересылка не настроена
        await update.message.reply_text(
            f"Вы написали: {text}\n\n"
            "ℹ️ Пересылка не настроена. Установите OWNER_ID в коде."
        )
        return

    try:
        # 1. Подтверждаем пользователю
        await update.message.reply_text("✅ Сообщение отправлено!")

        # 2. Пересылаем владельцу (если это не сам владелец)
        if user.id != OWNER_ID:
            await context.bot.send_message(
                chat_id=OWNER_ID,
                text=f"📨 От {user.first_name} (ID: {user.id}):\n{text}"
            )
            print(f"✓ Переслано сообщение от {user.first_name}")
        else:
            print(f"Владелец написал: {text}")

    except Exception as e:
        print(f"Ошибка: {e}")
        await update.message.reply_text("❌ Ошибка при отправке")


# Основная функция
def main():
    print("=" * 50)
    print("🤖 БОТ-ПЕРЕСЫЛЬЩИК")
    print("=" * 50)

    if BOT_TOKEN == "ВАШ_ТОКЕН":
        print("❌ ОШИБКА: Установите BOT_TOKEN!")
        return

    print(f"✓ Токен: {BOT_TOKEN[:15]}...")

    if not owner_id_set:
        print("❌ ВНИМАНИЕ: OWNER_ID не установлен!")
        print("Напишите боту /id чтобы узнать ваш user_id")
        print("Затем замените OWNER_ID = 0 на OWNER_ID = ваш_user_id")
    else:
        print(f"✓ Ваш ID: {OWNER_ID}")
        print("✓ Пересылка настроена")

    print("=" * 50)

    try:
        app = Application.builder().token(BOT_TOKEN).build()

        app.add_handler(CommandHandler("start", start))
        app.add_handler(CommandHandler("id", id_command))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

        print("✅ Бот запущен!")
        print("📱 Тестируйте...")
        print("=" * 50)

        app.run_polling()

    except Exception as e:
        print(f"❌ ОШИБКА ПРИ ЗАПУСКЕ: {e}")


if __name__ == '__main__':
    main()