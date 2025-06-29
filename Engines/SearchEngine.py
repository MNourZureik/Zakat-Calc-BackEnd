import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
from experta import KnowledgeEngine , DefFacts , Fact , Rule , L, TEST , AS , MATCH
from Models.Collector import Collector
from DataBase.Test.Questions import Questions
from DataBase.Test.FlowChart import FlowChart
from Models.Facts.State import State
from Models.Facts.Question import Question


class SearchEngine(KnowledgeEngine):
    def __init__(self, type, check):
        super().__init__()
        self._type = type
        self._check = check
        self._collector: Collector = Collector()

    @DefFacts()
    def init(self):
        yield Fact(type=self._type, check=self._check)

        # validate facts
        def get_questions():
            return [question for question in list(Questions.values())]

        def get_states():
            return [state for state in list(FlowChart.values())]

        load = {"question": get_questions, "state": get_states}
        for fact in load[self._type]():
            yield fact

    @Rule(
        Fact(type=L("state"), check=MATCH.check),
        AS.state << State(),
        TEST(lambda check, state: check(state)),
    )
    def search_for_state(self, state):
        self._collector.append("state", state)
        self.halt()

    @Rule(
        Fact(type=L("question"), check=MATCH.check),
        AS.question << Question(),
        TEST(lambda question, check: check(question)),
    )
    def search_for_question(self, question):
        self._collector.append("question", question)
        self.halt()

    def get_collector(self):
        return self._collector
