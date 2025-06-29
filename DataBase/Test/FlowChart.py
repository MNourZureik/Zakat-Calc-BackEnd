from Models.Facts.State import State

FlowChart = {
    "start": State(
        id="start",
        is_leaf=False,
        condition=lambda _: True,  # map input or *args
        question_id="tech",
        action=lambda self: print(self["id"]),
    ),
    "interested_in_tech": State(
        id="interested_in_tech",
        is_leaf=False,
        parent_id="start",
        condition=lambda interested: interested == "true",
        question_id="car",
        action=lambda self: print(self["id"]),
    ),
    "not_interested_in_tech": State(
        id="no_click",
        is_leaf=True,
        parent_id="start",
        condition=lambda interested: interested == "false",
        action=lambda self: print(self["id"]),
    ),
    "Doesn`t_have_car": State(
        id="Doesn`t_have_car",
        is_leaf=False,
        parent_id="interested_in_tech",
        condition=lambda hasCar: hasCar == "false",
        question_id="income",
        action=lambda self: print(self["id"]),
    ),
    "has_a_car": State(
        id="click",
        is_leaf=True,
        parent_id="interested_in_tech",
        condition=lambda hasCar: hasCar == "true",
        action=lambda self: print(self["id"]),
    ),
    "less_than": State(
        id="no_click",
        is_leaf=True,
        parent_id="Doesn`t_have_car",
        condition=lambda income: int(income) < 80000,
        action=lambda self: print(self["id"]),
    ),
    "grater_than": State(
        id="grater_than",
        is_leaf=False,
        parent_id="Doesn`t_have_car",
        condition=lambda income: int(income) >= 80000,
        question_id="gender",
        action=lambda self: print(self["id"]),
    ),
    "coffee": State(
        id="no_click",
        is_leaf=True,
        parent_id="grater_than",
        condition=lambda gender: gender == "female",
        action=lambda self: print(self["id"]),
    ),
    "robot": State(
        id="click",
        is_leaf=True,
        parent_id="grater_than",
        condition=lambda gender: gender == "male",
        action=lambda self: print(self["id"]),
    ),
}
