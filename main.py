import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from DataBase.Test.FlowChart import FlowChart
from Engines.LogicEngine import LogicEngine

le = LogicEngine(FlowChart["start"])
le.reset()
le.run()
