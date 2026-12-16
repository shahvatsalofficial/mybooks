from pathlib import Path
import pytest


def test_cli_missing_file_returns_2(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    code = main(["check", str(tmp_path / "missing.txt")])
    captured = capsys.readouterr()
    assert code == 2
    assert "Error: file not found" in captured.err
