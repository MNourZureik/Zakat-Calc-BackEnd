from QuestionEngine import QuestionEngine
from Questioning.Question import Question
from Questioning.Validator import *

engine = QuestionEngine(
    Question(
        id="0",
        text="how old are you ?",
        key="age",
        validator=Validator(
            checker=lambda age:  is_integer(age) and 0 < int(age) < 200,
            question_type="int",
        ),
    )
)
engine.reset()
engine.run()
print(engine.get_collector().get('age'))
