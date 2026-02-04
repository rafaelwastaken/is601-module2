import pytest
from calculator.calculator import add, subtract, multiply, divide, power, modulo, floor_divide

def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(1.5, 2.5) == 4.0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(1, 1) == 0
    assert subtract(0, 5) == -5
    assert subtract(10.5, 0.5) == 10.0

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 10) == 0
    assert multiply(2.5, 2) == 5.0

def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3
    assert divide(5, 2) == 2.5
    assert divide(-10, 2) == -5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_power():
    assert power(2, 3) == 8
    assert power(3, 2) == 9
    assert power(4, 0.5) == 2.0
    assert power(2, 0) == 1

def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(10, 2) == 0
    assert modulo(10, 4) == 2

def test_modulo_by_zero():
    with pytest.raises(ZeroDivisionError):
        modulo(10, 0)

def test_floor_divide():
    assert floor_divide(10, 3) == 3
    assert floor_divide(10, 2) == 5
    assert floor_divide(10, 4) == 2

def test_floor_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        floor_divide(10, 0)
