class Validator:
    def __init__(self, question_type, checker):
        self.question_type = question_type
        self.checker = checker

def is_integer(s: str):
    return s and s[(s[0] in ["+", "-"]) :].isdigit()
