from question_classes import ListQuestion

question_1 = ListQuestion("Какое животное является млекопитающим?","Корова", ["Комар","Лягушка"])
question_2 = ListQuestion("Какой дом выше?","5 метров", ["3 метра","2 метра","6 метров"])
question_3 = ListQuestion("Какой цвет противоположен синему?","Красный", ["Бирюзовый","Фиолетовый","Оранжевый","Зелёный"])

questions = [question_1,question_2,question_3]
# print(question_1.form_question())
# print(question_1.is_answer_true("Корова"))
# print(question_1.is_answer_true("Не корова"))

# print(question_2.form_question())
# print(question_3.form_question())