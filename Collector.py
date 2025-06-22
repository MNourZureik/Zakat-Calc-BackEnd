from experta import Fact, Field

# store answers of the Questions
class Collector():
    _data = {}
    def __init__(self , _data):
        self._data = _data

    
    def setData(self , data :dict):
        self._data = data
    
    def getData(self):
        return self._data
    
    def addData(self , key , value):
        self._data[key] = value