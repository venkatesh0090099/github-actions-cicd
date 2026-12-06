
from app import calculate_total, calculate_discount


def test_calculate_total():
    assert calculate_total(500, 2) == 1000



def test_calculate_discount():
    assert calculate_discount(1000, 10) == 900


def test_zero_quantity():
    assert calculate_total(500, 0) == 0


def test_no_discount():
    assert calculate_discount(1000, 0) == 1000
