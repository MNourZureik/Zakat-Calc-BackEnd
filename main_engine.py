from QuestionEngine import QuestionEngine
from Collector import CollectorEngine
from Questioning.Question import Question
from Questioning.Validator import *

data = {}
answersCollector = CollectorEngine(data)

engine = QuestionEngine(collector=answersCollector)
engine.declare(
    *[
        Question(
            id="0",
            text="how old are you ?",
            key="age",
            validator=Validator(
                checker=lambda age: 100 > int(age) > 0 and is_integer(age),
                question_type="int",
            ),
        )
    ]
)
engine.run()
engine.collector.getData()
