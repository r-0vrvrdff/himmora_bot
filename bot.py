import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import hashlib
import os # Добавили для безопасности

# Берем токен из переменных окружения сервера (Render)
TOKEN = os.environ.get('BOT_TOKEN')

if not TOKEN:
    print("ОШИБКА: Токен не найден! Добавь переменную BOT_TOKEN.")
    exit()

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    hex_id = hashlib.md5(str(user_id).encode()).hexdigest().upper()
    
    text = (
        f"👋 <b>ДОБРО ПОЖАЛОВАТЬ! {user_name}</b> \n\n"
        f"<b>HIMMORA ONE</b> — Наслаждайся игрой по-новому.\n\n"
        f"<blockquote>💳 Ваш ID: <code>{hex_id}</code></blockquote>"
    )

    markup = InlineKeyboardMarkup()
    btn_bot = InlineKeyboardButton(text="🌐 ПЕРЕЙТИ В БОТА", url="https://t.me/himmoraonebot/app")
    btn_support = InlineKeyboardButton(text="💬 ПОДДЕРЖКА", url="https://t.me/himmoraoneceo")
    
    markup.add(btn_bot)
    markup.add(btn_support)

    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode='HTML')

print("Бот запущен...")
bot.infinity_polling()