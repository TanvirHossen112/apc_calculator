"""
division.py
-----------
This class does the arithmatic operation of division against to "÷"
"""

from operations.basic_operation import BasicOperation

class Division(BasicOperation):

    def __init__(self):
        super().__init__("Division", "÷")

    def execute(self, *args: float) -> float:
        self.validate(*args)
        if args[1] == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return args[0] / args[1]