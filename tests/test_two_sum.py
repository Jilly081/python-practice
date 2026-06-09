import pytest

from src.two_sum import two_sum


def test_basic():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_no_solution_raises():
    with pytest.raises(ValueError):
        two_sum([1, 2, 3], 10)
