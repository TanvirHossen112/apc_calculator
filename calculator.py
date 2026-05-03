"""
calculator.py
-------------
The Calculator class is the engine that used to connect together every Operation,
maintains a history of computations, and exposes a functions for the UI.
"""

from functools import reduce
from typing import List, Tuple

from operations import (
    Addition, Subtraction, Multiplication, Division,
    SquareRoot, Power, Exponential, Logarithm,
    Sine, Cosine, Tangent, Operation,
)


class Calculator:
    """
    Multiple instances of this class are being create for each ui instance.
    """


    def __init__(self, owner: str = "default"):
        self.owner = owner
        self.history: List[Tuple[str, float]] = []

        op_classes = [
            Addition, Subtraction, Multiplication, Division,
            SquareRoot, Power, Exponential, Logarithm,
            Sine, Cosine, Tangent,
        ]
        op_instances = []
        for cls in op_classes:
            op_instances.append(cls())
        self.operations = {op.symbol: op for op in op_instances}


    def calculate(self, symbol: str, raw_inputs: List[str]) -> float:
        if symbol not in self.operations:
            raise KeyError(f"Unknown operation symbol: {symbol!r}")

        try:
            operands = list(map(float, raw_inputs))
        except ValueError as exc:
            raise ValueError(f"Invalid numeric input: {exc}") from exc

        op: Operation = self.operations[symbol]
        result = op.execute(*operands)

        expression = self._format_expression(op, operands)
        self.history.append((expression, result))
        return result


    def successful_history(self) -> List[Tuple[str, float]]:
        return list(filter(lambda entry: _is_finite(entry[1]), self.history))


    def chain_results(self) -> float:
        return reduce(lambda acc, entry: acc + entry[1], self.history, 0.0)


    def clear_history(self) -> None:
        self.history.clear()


    @staticmethod
    def _format_expression(op: Operation, operands: List[float]) -> str:
        if len(operands) == 2:
            return f"{operands[0]} {op.symbol} {operands[1]}"
        return f"{op.symbol}({operands[0]})"


    def __repr__(self) -> str:
        return f"<Calculator owner={self.owner!r} history_size={len(self.history)}>"


def _is_finite(value: float) -> bool:
    import math
    return isinstance(value, (int, float)) and not (math.isnan(value) or math.isinf(value))
