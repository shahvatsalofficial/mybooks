import pytest


def is_deal(current: float, target: float) -> bool:
    if current < 0 or target < 0:
        raise ValueError("Prices must be non-negative")
    return current <= target


@pytest.mark.parametrize(
    ("current", "target", "expected"),
    [(79.0, 85.0, True), (85.0, 85.0, True), (90.0, 85.0, False)],
)
def test_is_deal(current: float, target: float, expected: bool) -> None:
    assert is_deal(current, target) is expected


def test_is_deal_negative_raises() -> None:
    with pytest.raises(ValueError):
        is_deal(-1.0, 50.0)
