# test_divide.py
def safe_divide(a: float, b: float) -> float | None:
    """Divide a by b, returning None on ZeroDivisionError."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def test_safe_divide_normal():
    assert safe_divide(10, 2) == 5.0


def test_safe_divide_zero():
    assert safe_divide(10, 0) is None
