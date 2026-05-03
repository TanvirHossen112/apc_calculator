"""
exponential.py
--------------
This class does the advance arithmatic operation of exponential formula against to "e^"
"""
import math
from operations.advanced_operation import AdvancedOperation

class Exponential(AdvancedOperation):

    def __init__(self):
        super().__init__("Exponential", "e^")

    def execute(self, *args: float) -> float:
        if len(args) != 1:
            raise ValueError("Exponential requires exactly 1 operand.")
        return math.exp(args[0])
