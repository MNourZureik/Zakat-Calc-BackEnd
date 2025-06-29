class Helpers: 
    @staticmethod
    def  is_integer(s: str):
        return s and s[(s[0] in ["+", "-"]) :].isdigit()
