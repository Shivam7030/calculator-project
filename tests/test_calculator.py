import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()

def test_add(calc):
    assert calc.add(3, 2) == 5
    assert calc.add(-1, 1) == 0
    assert calc.add(2.5, 0.5) == 3.0

def test_subtract(calc):
    assert calc.subtract(5, 3) == 2
    assert calc.subtract(-2, -3) == 1

def test_subtract_larger_from_smaller_returns_negative(calc):
    assert calc.subtract(3, 5) == -2
    assert calc.subtract(0, 1) == -1
    assert calc.subtract(-1, 2) == -3
    assert calc.subtract(2.5, 5.0) == -2.5

def test_divide(calc):
    assert calc.divide(10, 2) == 5
    assert pytest.approx(calc.divide(7, 2), 0.0001) == 3.5

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(10, 0)

def test_mock_divide(monkeypatch, calc):
    def fake_divide(a, b):
        return 100

    monkeypatch.setattr(calc, "divide", fake_divide)

    result = calc.divide(5, 5)
    assert result == 100

