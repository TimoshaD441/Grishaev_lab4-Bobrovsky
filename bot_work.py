import telebot
from telebot import apihelper

from environment import TOKEN,PROXY_URL

if PROXY_URL:
    apihelper.proxy = {
        "http": PROXY_URL,
        "https": PROXY_URL,
    }
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Бот запустился")

bot.infinity_polling()
