import pytest
from calculator import apply_discount


def test_valid_numbers():
    assert apply_discount(100, 10) == 90.0
    assert apply_discount(50, 0) == 50.0
    assert apply_discount(50, 100) == 0.0


def test_floats():
    assert apply_discount(45.50, 10) == 40.95


def test_invalid_inputs():
    with pytest.raises(ValueError):
        apply_discount(-50, 10)  # Negative price!

    with pytest.raises(ValueError):
        apply_discount(100, -10)  # Negative discount!

    with pytest.raises(ValueError):
        apply_discount(100, 150)  # Discount over 100%!
