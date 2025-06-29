import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
from experta import KnowledgeEngine, DefFacts, Rule, L, AS
from Engines.QuestionEngine import QuestionEngine
from Engines.SearchEngine import SearchEngine
from Models.Facts.State import State
from Models.Facts.Question import Question


class LogicEngine(KnowledgeEngine):
    def __init__(self, state: State):
        super().__init__()
        self._state = state

    @DefFacts()
    def init(self):
        yield self._state

    def _ask(self, question_id):
        se = SearchEngine("question", lambda question: question["id"] == question_id)
        se.reset()
        se.run()

        question = Question(**(se.get_collector().get("question")))

        qe = QuestionEngine(question)
        qe.reset()
        qe.run()
        return qe.get_collector().get(question["key"])

    @Rule(AS.state << State(is_leaf=L(True)))
    def leaf_state(self, state):
        state["action"](state)
        self.halt()

    @Rule(AS.state << State(is_leaf=L(False)))
    def non_leaf_state(self, state):
        state["action"](state)

        value = self._ask(state["question_id"])
        se = SearchEngine(
            "state",
            lambda _state: _state["parent_id"] == state["id"]
            and _state["condition"](value),
        )
        se.reset()
        se.run()
        self.declare(State(**(se.get_collector().get("state"))))
