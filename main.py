from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
# Loops through each dictionary item in the question_data list.
for item in question_data:
    # Creates a new object from the Question class and uses the key(text) and value(answer) from the list as inputs.
    new_question = Question(
        item["text"],
        item["answer"]
    )
    question_bank.append(new_question)
    
for question in question_bank:
    print(question.text, question.answer)