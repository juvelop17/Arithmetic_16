"""arithmetic.operations 단위 테스트."""

import pytest

from arithmetic.exceptions import DivisionByZeroError
from arithmetic.operations import add, divide, multiply, subtract


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (0, 0, 0), (-1, 1, 0)])
def test_add(a, b, expected):
    assert add(a, b) == expected


def test_add_float_uses_approx_for_binary_fp():
    assert add(0.1, 0.2) == pytest.approx(0.3)


@pytest.mark.parametrize("a,b,expected", [(5, 3, 2), (0, 0, 0), (-1, -1, 0)])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(2, 3, 6), (0, 5, 0), (-2, 3, -6)])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(6, 3, 2.0), (5, 2, 2.5), (1, 4, 0.25)])
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero_raises():
    with pytest.raises(DivisionByZeroError) as exc:
        divide(1, 0)
    assert "0" in str(exc.value)


def test_divide_by_zero_float_zero():
    with pytest.raises(DivisionByZeroError):
        divide(1.0, 0.0)
