# test_price_parser.py
import pytest


def normalize_price(raw: str) -> float:
    cleaned = raw.strip().lstrip("$€£").replace(",", "")
    value = float(cleaned)
    if value < 0:
        raise ValueError("Price cannot be negative")
    return round(value, 2)


@pytest.mark.parametrize(
    ("raw_input", "expected"),
    [
        ("$84.50", 84.50),
        ("$1,299.00", 1299.00),
        ("  29.99 ", 29.99),
        ("€19.95", 19.95),
        ("0.00", 0.0),
    ],
)
def test_normalize_price_valid_inputs(raw_input: str, expected: float) -> None:
    assert normalize_price(raw_input) == expected


@pytest.mark.parametrize("bad_input", ["", "N/A", "-5.00"])
def test_normalize_price_rejects_invalid(bad_input: str) -> None:
    with pytest.raises(ValueError):
        normalize_price(bad_input)
