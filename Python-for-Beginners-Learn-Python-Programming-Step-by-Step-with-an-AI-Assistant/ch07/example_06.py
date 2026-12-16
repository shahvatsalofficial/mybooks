# test_parametrize_demo.py — Data-driven unit tests
import pytest
from safe_parsing import parse_positive_int


@pytest.mark.parametrize(
    "raw,expected",
    [("10", 10), (" 45 ", 45), ("0", None), ("-5", None), ("abc", None)],
)
def test_parse_positive_int(raw: str, expected: int | None):
    assert parse_positive_int(raw) == expected
