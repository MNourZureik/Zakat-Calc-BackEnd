from Models.Facts.Question import Question
from Models.Validator import Validator
from Models.Helpers import Helpers as Help

Questions:dict = {
    "tech": Question(
        id="tech",
        text="Are you interested in tech?",
        key="tech_interested",
        validator=Validator(
            question_type="bool", checker=lambda value: value in ["true", "false"]
        ),
    ),
    "car": Question(
        id="car",
        text="Do you have a car?",
        key="car_ownership",
        validator=Validator(
            question_type="bool",
            checker=lambda a: a in ["true", "false"],
        ),
    ),
    "income": Question(
        id="income",
        text="What is you annual income?",
        key="annual_income",
        validator=Validator(
            question_type="int",
            checker=lambda key: Help.is_integer(key),
        ),
    ),
    "gender": Question(
        id="gender",
        text="What is your gender?",
        key="gender",
        validator=Validator(
            question_type="multiple-choices",
            checker=lambda key: key in ["male", "female"],
        ),
    ),
}
