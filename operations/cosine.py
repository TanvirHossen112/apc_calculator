"""
cosine.py
---------
This class does the advance arithmatic operation of cosine formula against to "cos()"
"""
import math
from operations.advanced_operation import AdvancedOperation

class Cosine(AdvancedOperation):

    def __init__(self):
        super().__init__("Cosine", "cos")

    def execute(self, *args: float) -> float:
        if len(args) != 1:
            raise ValueError("Cosine requires exactly 1 operand.")
        return math.cos(math.radians(args[0]))