"""Example tests showing the pattern: one test per behaviour."""

import pytest

from example_calc import add, divide, mean


def test_adds_two_numbers():
    assert add(2, 3) == 5


def test_adds_negative_numbers():
    assert add(-1, -4) == -5


def test_divides_two_numbers():
    assert divide(10, 4) == 2.5


def test_divide_rejects_zero_divisor():
    with pytest.raises(ValueError, match="divide by zero"):
        divide(1, 0)


def test_mean_of_list():
    assert mean([2, 4, 6]) == 4


def test_mean_of_single_item_is_that_item():
    assert mean([7]) == 7


def test_mean_rejects_empty_list():
    with pytest.raises(ValueError, match="empty"):
        mean([])
