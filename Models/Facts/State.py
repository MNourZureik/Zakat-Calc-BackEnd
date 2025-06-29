import collections
import collections.abc

collections.Mapping = collections.abc.Mapping

from experta import Fact , Field

class State(Fact):
    id = Field(str, True)
    parent_id = Field(str, False, "_")
    is_leaf = Field(bool, False, False)
    action = Field(callable, True)
    question_id = Field(str)
    condition = Field(callable)
