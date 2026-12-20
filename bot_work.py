import telebot
from telebot import apihelper
from environment import TOKEN,PROXY_URL
from question_samples import get_question

if PROXY_URL:
    apihelper.proxy = {
        "http": PROXY_URL,
        "https": PROXY_URL,
    }
bot = telebot.TeleBot(TOKEN)

question_active = {}

@bot.message_handler(commands=["start"])
def start(message):
    question_active[message.chat.id] = None
    bot.send_message(message.chat.id, "Bot start")
    bot.send_message(message.chat.id, "Random question /random_question")

@bot.message_handler(commands=["random_question"])
def random_question(message):
    question_active[message.chat.id] = get_question()
    bot.send_message(message.chat.id, question_active[message.chat.id].form_question())

@bot.message_handler(func=lambda message: True)
def message_handler(message):
    if question_active[message.chat.id]:
        if question_active[message.chat.id].is_answer_true(message.text):
            bot.send_message(message.chat.id, "Correct answer")
            question_active[message.chat.id] = None
        else:
            bot.send_message(message.chat.id, "Incorrect answer")

# @bot.message_handler(func=lambda message: True )
# def echo(message):
#     bot.send_message(message.chat.id, message .text)
def run_bot():
    bot.infinity_polling()
