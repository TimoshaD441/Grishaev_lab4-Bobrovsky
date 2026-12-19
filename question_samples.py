import requests
import requests.api

from question_classes import ListQuestion
import html

def get_question():
    request = requests.get("https://opentdb.com/api.php?amount=1")
    data = request.json()["results"][0]
    question_text = html.unescape(data["question"])
    true_answer = html.unescape(data["correct_answer"])
    wrong_answers = html.unescape(data["incorrect_answers"])
    question = ListQuestion(question_text,true_answer,wrong_answers)
    return question

# print(get_question().form_question())
#
# question_1 = ListQuestion("Какое животное является млекопитающим?","Корова", ["Комар","Лягушка"])
# question_2 = ListQuestion("Какой дом выше?","5 метров", ["3 метра","2 метра","6 метров"])
# question_3 = ListQuestion("Какой цвет противоположен синему?","Красный", ["Бирюзовый","Фиолетовый","Оранжевый","Зелёный"])
#
# questions = [question_1,question_2,question_3]
# print(question_1.form_question())
# print(question_1.is_answer_true("Корова"))
# print(question_1.is_answer_true("Не корова"))

# print(question_2.form_question())
# print(question_3.form_question())