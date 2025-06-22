from Questioning.Answer import Answer
from Questioning.Question import Question
from Collector import CollectorEngine
from experta import KnowledgeEngine, MATCH, NOT, AS, TEST, Rule, DefFacts, L


class QuestionEngine(KnowledgeEngine):

    def __init__(self, collector: CollectorEngine):
        super().__init__()
        self.collector = collector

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
        salience=1,
    )
    def validate(self, question, answer, value):
        def validated(self: QuestionEngine, question, answer):
            self.collector.addData(question["text"], answer["value"])
            self.retract(question)
            self.retract(answer)

        def invalidated(self, question, answer):
            self.retract(answer)
            self.modify(question)

        actions = {True: validated, False: invalidated}

        validation_res = question.get("validator").checker(value)

        actions[validation_res](self, question, answer)

    # @Rule(
    #     AS.answer << Answer(key=MATCH.key, value=MATCH.value),
    #     AS.collector << AnswersCollector(),
    #     TEST(lambda collector, key: not hasattr(collector, key)),
    #     salience=0,
    # )
    # def collect(self, answer, collector, key, value):

    #     self.modify(collector, **{key: value})
    #     self.retract(answer)
    #     self.get_collected_answers()
