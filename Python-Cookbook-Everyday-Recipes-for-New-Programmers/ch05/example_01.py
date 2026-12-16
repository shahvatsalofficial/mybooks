# test_watchlist_io.py
from pathlib import Path
import pytest


def parse_watchlist_lines(path: Path) -> list[tuple[str, float]]:
    items: list[tuple[str, float]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        sku, price_str = [p.strip() for p in line.split(",")]
        items.append((sku.upper(), float(price_str)))
    return items


def test_parse_watchlist_skips_comments_and_blanks(tmp_path: Path) -> None:
    wl = tmp_path / "watchlist.txt"
    wl.write_text("# comment\n\nmech-kb, 85.00\nusb-hub, 29.99\n", encoding="utf-8")

    result = parse_watchlist_lines(wl)

    assert result == [("MECH-KB", 85.0), ("USB-HUB", 29.99)]


def test_parse_watchlist_raises_on_bad_price(tmp_path: Path) -> None:
    wl = tmp_path / "bad.txt"
    wl.write_text("MECH-KB, free\n", encoding="utf-8")

    with pytest.raises(ValueError):
        parse_watchlist_lines(wl)
