import pytest
from calculator import Calculator

calc = Calculator()


@pytest.mark.parametrize("a,b,result", [(2, 3, 5), (-2, 2, 0), (0, 0, 0)])
def test_add(a, b, result):
    assert calc.add(a, b) == result


@pytest.mark.parametrize("a,b,result", [(6, 2, 3), (-5, 2, -2.5), (0, 3, 0)])
def test_divide(a, b, result):
    assert calc.divide(a, b) == result


def test_zero():
    with pytest.raises(ZeroDivisionError):
        calc.divide(1, 0)


@pytest.mark.parametrize("n,result", [
    (-1, False), (0, False), (1, False), (2, True),
    (7, True), (9, False), (25, False),
])
def test_prime(n, result):
    assert calc.is_prime_number(n) is result
