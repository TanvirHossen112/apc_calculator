"""
power.py
--------
This class does the advance arithmatic operation of power formula against to "^"
"""
import math
from operations.advanced_operation import AdvancedOperation

class Power(AdvancedOperation):

    def __init__(self):
        super().__init__("Power", "^")

    def execute(self, *args: float) -> float:
        if len(args) != 2:
            raise ValueError("Power requires exactly 2 operands.")
        return math.pow(args[0], args[1])