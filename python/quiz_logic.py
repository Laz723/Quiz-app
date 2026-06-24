# quiz_logic.py
class QuizLogic:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.current_question_index = 0

    def get_current_question(self):
        if self.has_more_questions():
            return self.questions[self.current_question_index]
        return None

    def check_answer(self, selected_index):
        correct_index = self.questions[self.current_question_index]["answer"]
        if selected_index == correct_index:
            self.score += 1
            return True
        return False

    def next_question(self):
        self.current_question_index += 1

    def has_more_questions(self):
        return self.current_question_index < len(self.questions)

    def get_score(self):
        return self.score
        
    def get_total_questions(self):
        return len(self.questions)