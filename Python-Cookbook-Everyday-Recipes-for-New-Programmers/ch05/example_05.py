# test_cli_output.py
import sys
import pytest


def report_status(sku: str, price: float, target: float) -> int:
    if price < 0:
        print(f"ERROR: invalid price for {sku}", file=sys.stderr)
        return 2
    tag = "DEAL" if price <= target else "WATCH"
    print(f"{tag}: {sku} at ${price:.2f}")
    return 0


def test_report_status_prints_deal(capsys: pytest.CaptureFixture[str]) -> None:
    code = report_status("MECH-KB", 79.0, 85.0)
    captured = capsys.readouterr()
    assert code == 0
    assert "DEAL: MECH-KB at $79.00" in captured.out
    assert captured.err == ""


def test_report_status_negative_price_writes_stderr(capsys: pytest.CaptureFixture[str]) -> None:
    code = report_status("MECH-KB", -5.0, 85.0)
    captured = capsys.readouterr()
    assert code == 2
    assert "ERROR: invalid price" in captured.err
