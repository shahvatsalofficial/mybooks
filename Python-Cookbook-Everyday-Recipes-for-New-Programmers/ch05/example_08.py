from pathlib import Path
import pytest


@pytest.fixture
def seeded_watchlist(tmp_path: Path) -> Path:
    path = tmp_path / "watchlist.txt"
    path.write_text("MECH-KB,85\nUSB-HUB,35\nMECH-KB,85\n", encoding="utf-8")
    return path


def test_seeded_line_count(seeded_watchlist: Path) -> None:
    lines = seeded_watchlist.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 3


def test_seeded_unique_skus(seeded_watchlist: Path) -> None:
    skus = {line.split(",")[0] for line in seeded_watchlist.read_text(encoding="utf-8").splitlines()}
    assert skus == {"MECH-KB", "USB-HUB"}
