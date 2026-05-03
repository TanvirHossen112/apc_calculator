"""
tangent.py
----------
This class does the advance arithmatic operation of tangent formula against to "tan()"
"""
import math
from operations.advanced_operation import AdvancedOperation

class Tangent(AdvancedOperation):

    def __init__(self):
        super().__init__("Tangent", "tan")

    def execute(self, *args: float) -> float:
        if len(args) != 1:
            raise ValueError("Tangent requires exactly 1 operand.")
        if math.isclose(math.cos(math.radians(args[0])), 0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle.")
        return math.tan(math.radians(args[0]))