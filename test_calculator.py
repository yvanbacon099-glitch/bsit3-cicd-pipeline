import pytest
from calculator import add, subtract, divide

def test_add():
    assert add(3, 5) == 8

def test_subtract():
    assert subtract(10, 4) == 6

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)