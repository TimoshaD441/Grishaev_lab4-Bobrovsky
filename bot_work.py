import telebot
from telebot import apihelper
from environment import TOKEN,PROXY_URL
from question_samples import questions
import random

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
    bot.send_message(message.chat.id, "Бот запустился")
    bot.send_message(message.chat.id, "Для случайного вопроса /random_question")

@bot.message_handler(commands=["random_question"])
def random_question(message):
    random.shuffle(questions)
    question_active[message.chat.id] = questions[0]
    bot.send_message(message.chat.id, question_active[message.chat.id].form_question())

@bot.message_handler(func=lambda message: True)
def message_handler(message):
    if question_active[message.chat.id]:
        if question_active[message.chat.id].is_answer_true(message.text):
            bot.send_message(message.chat.id, "Ответ верный!")
            question_active[message.chat.id] = None
        else:
            bot.send_message(message.chat.id, "Ответ не верный")

# @bot.message_handler(func=lambda message: True )
# def echo(message):
#     bot.send_message(message.chat.id, message .text)

bot.infinity_polling()
