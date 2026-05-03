"""
logarithm.py
------------
This class does the advance arithmatic operation of tangent formula against to "ln()"
"""
import math
from operations.advanced_operation import AdvancedOperation

class Logarithm(AdvancedOperation):
    def __init__(self):
        super().__init__("Natural Log", "ln")

    def execute(self, *args: float) -> float:
        if len(args) != 1:
            raise ValueError("Logarithm requires exactly 1 operand.")
        if args[0] <= 0:
            raise ValueError("Logarithm is undefined for non-positive numbers.")
        return math.log(args[0])