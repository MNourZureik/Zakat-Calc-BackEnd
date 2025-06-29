import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
from Models.Facts.Answer import Answer
from Models.Facts.Question import Question
from Models.Collector import Collector
from experta import KnowledgeEngine, MATCH, NOT, AS, Rule, DefFacts, L


class QuestionEngine(KnowledgeEngine):
    
    def __init__(self, question: Question):
        super().__init__()
        self._question = question
        self._collector:Collector = Collector()
    
    @DefFacts()
    def init(self):
        yield self._question

    @Rule(
        Question(id=MATCH.id, text=MATCH.text, key=MATCH.key),
        NOT(Answer(question_id=L(MATCH.id))),
    )
    def ask(self, id, text, key):
        answer_value = input(text)
        self.declare(Answer(question_id=id, value=answer_value, key=key))

    @Rule(
        AS.question << Question(id=MATCH.id),
        AS.answer << Answer(question_id=MATCH.id, value=MATCH.value),
    )
    def validate(self, question, answer, value):
        def validated(self: QuestionEngine, question, answer):
            self._collector.append(question["key"], answer["value"])
            self.retract(question)

        def invalidated(self, question, answer):
            self.modify(question)

        actions = {True: validated, False: invalidated}

        validation_res = question.get("validator").checker(value)

        actions[validation_res](self, question, answer)
        
        self.retract(answer)
        
    def get_collector(self):
        return self._collector
