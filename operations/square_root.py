"""
square_root.py
--------------
This class does the advance arithmatic operation of square root formula against to "√"
"""
import math
from operations.advanced_operation import AdvancedOperation

class SquareRoot(AdvancedOperation):

    def __init__(self):
        super().__init__("Square Root", "√")

    def execute(self, *args: float) -> float:
        if len(args) != 1:
            raise ValueError("Square Root requires exactly 1 operand.")
        if args[0] < 0:
            raise ValueError("Cannot compute square root of a negative number.")
        return math.sqrt(args[0])