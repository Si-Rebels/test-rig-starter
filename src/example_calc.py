"""Example module: a tiny calculator. Replace with your own code."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def divide(a: float, b: float) -> float:
    """Divide a by b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def mean(numbers: list[float]) -> float:
    """Average of a non-empty list. Raises ValueError on empty input."""
    if not numbers:
        raise ValueError("mean of empty list")
    return sum(numbers) / len(numbers)
