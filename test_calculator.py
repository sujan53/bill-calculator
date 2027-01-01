import pytest
from calculator import calculate_total

def test_calculate_total():
    assert calculate_total(100, 3) == 300

def test_zero_price():
    assert calculate_total(0, 3) == 0

def test_single_product():
    assert calculate_total(100, 1) == 100

def test_negative_quantity():
    with pytest.raises(ValueError):
        calculate_total(100, -2)

def test_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-100, 3)

def test_zero_quantity():
    with pytest.raises(ValueError):
        calculate_total(100, 0)
