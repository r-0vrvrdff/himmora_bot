import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import hashlib
import os
from flask import Flask, request # Добавили Flask

TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

# Создаем фейковый веб-сервер
app = Flask(__name__)

@app.route('/')
def index():
    return "Bot is running!"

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

# Запускаем бота в отдельном потоке, чтобы он не мешал веб-серверу
import threading
threading.Thread(target=bot.infinity_polling).start()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
