# test_expense_parser.py
import pytest


def parse_expense_line(line: str) -> dict:
    """Parse 'item,amount' into a validated expense dictionary."""
    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 2 or not parts[0]:
        raise ValueError("Expected 'item,amount' format.")
    amount = float(parts[1])
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    return {"item": parts[0], "amount": amount}


def test_valid_line():
    assert parse_expense_line("Coffee, 4.50") == {"item": "Coffee", "amount": 4.5}


def test_missing_comma():
    with pytest.raises(ValueError, match="format"):
        parse_expense_line("Coffee 4.50")


def test_negative_amount():
    with pytest.raises(ValueError, match="negative"):
        parse_expense_line("Coffee,-2.00")
