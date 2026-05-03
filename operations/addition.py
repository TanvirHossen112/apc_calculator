"""
addition.py
-----------
This class does the arithmatic operation of addition against to "+"
"""
from operations.basic_operation import BasicOperation

class Addition(BasicOperation):

    def __init__(self):
        super().__init__("Addition", "+")

    def execute(self, *args: float) -> float:
        self.validate(*args)
        return args[0] + args[1]