"""
advanced_operations.py
----------------------
Concrete classes for advanced mathematical operations:
square root, power, exponential, logarithm, and trigonometric functions.
All inherit from the abstract `Operation` class.
"""

from operations.base_operation import Operation


class AdvancedOperation(Operation):
    
    def __init__(self, name: str, symbol: str):
        super().__init__(name, symbol)
