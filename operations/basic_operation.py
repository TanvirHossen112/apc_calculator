"""
basic_operations.py
-------------------
Concrete classes for the four basic arithmetic operations. 
All inherit from the abstract `Operation` class.
"""

from operations.base_operation import Operation


class BasicOperation(Operation):

    def __init__(self, name: str, symbol: str):
        super().__init__(name, symbol)

    def validate(self, *args: float) -> None:
        """Ensure exactly two operands are supplied."""
        if len(args) != 2:
            raise ValueError(f"{self.name} requires exactly 2 operands, got {len(args)}.")
