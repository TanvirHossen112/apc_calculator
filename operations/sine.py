"""
sine.py
-------
This class does the advance arithmatic operation of tangent formula against to "sin()"
"""
import math
from operations.advanced_operation import AdvancedOperation

class Sine(AdvancedOperation):

    def __init__(self):
        super().__init__("Sine", "sin")

    def execute(self, *args: float) -> float:
        if len(args) != 1:
            raise ValueError("Sine requires exactly 1 operand.")
        return math.sin(math.radians(args[0]))