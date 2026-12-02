class QuizBrain:
    def __init__(self, question_list_input):
        self.question_number = 0
        self.question_list = question_list_input
        self.score = 0

    def still_has_questions(self):
        """Checks the length of question list (how many questions it has) and if the user goes over the amount of
        questions it has it will return false."""
        return self.question_number < len(self.question_list)

    def next_question(self):
        """This takes the question list (which is made up of a self.text and self.answer attributes (see question_model)
        and finds the current question index (based on self.question_number) and assigns it to a variable.
        The user_answer input will ask them for their answer."""
        current_question = self.question_list[self.question_number]
        # This increases the current question number by 1 since question_number starts at 0 but the user is on the first question.
        self.question_number += 1
        user_answer = input(f"Q.{self.question_number}: {current_question.text} (True/False?): ").lower()
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        if user_answer == correct_answer.lower():
            print("Correct!")
            self.score += 1
        else:
            print("Wrong!")
        print(f"Your current score is {self.score}/{self.question_number}")
        print("\n")



