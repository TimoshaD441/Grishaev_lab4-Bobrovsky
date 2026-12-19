class Question:
    def __init__(self,input_question_text:str,input_true_answer:str ):
        self.question_text = input_question_text
        self.true_answer = input_true_answer
    def get_question(self):
        return self.question_text
    def get_true_answer(self):
        return self.true_answer
    def is_answer_true(self, answer: str):
        if answer == self.true_answer:
            return 1
        else:
            return 0

class ListQuestion(Question):
    def __init__ (self, input_question_text:str, input_true_answer:str, input_wrong_answers: list):
        super().__init__(input_question_text,input_true_answer)
        self.answers = input_wrong_answers.copy() + [self.true_answer]
    def form_question(self):
        formed_question = self.question_text + "\n"
        formed_question += "Варианты ответа:\n"
        for index_answer in range(len(self.answers)):
            formed_question += str(index_answer+1) + ". " + self.answers[index_answer] + "\n"
        return formed_question
    def get_answers(self):
        return self.answers