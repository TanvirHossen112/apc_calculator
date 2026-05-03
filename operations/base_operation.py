"""
base_operation.py
-----------------
This is an abstract class for all operation type concrete classes
"""

from abc import ABC, abstractmethod


class Operation(ABC):

    def __init__(self, name: str, symbol: str):
        self.name = name
        self.symbol = symbol

    @abstractmethod
    def execute(self, *args: float) -> float:
        raise NotImplementedError("Subclasses must implement execute().")

    def __str__(self) -> str:
        return f"{self.name} ({self.symbol})"
