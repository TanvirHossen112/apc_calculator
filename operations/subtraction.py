"""
subtraction.py
-----------
This class does the arithmatic operation of subtraction against to "-"
"""

from operations.basic_operation import BasicOperation

class Subtraction(BasicOperation):

    def __init__(self):
        super().__init__("Subtraction", "-")

    def execute(self, *args: float) -> float:
        self.validate(*args)
        return args[0] - args[1]