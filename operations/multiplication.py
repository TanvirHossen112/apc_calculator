"""
multipication.py
-----------
This class does the arithmatic operation of multipication against to "x"
"""

from operations.basic_operation import BasicOperation

class Multiplication(BasicOperation):

    def __init__(self):
        super().__init__("Multiplication", "×")

    def execute(self, *args: float) -> float:
        self.validate(*args)
        return args[0] * args[1]