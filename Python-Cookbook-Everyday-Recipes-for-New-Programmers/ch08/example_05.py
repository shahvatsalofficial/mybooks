from pathlib import Path
import tempfile


def smoke_test_cli() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        wl = Path(tmp) / "watchlist.txt"
        wl.write_text("MECH-KB | 85.00 | https://example.com/kb\n", encoding="utf-8")
        exit_code = main(["check", str(wl), "--dry-run"])
        print("CLI exit code:", exit_code)


if __name__ == "__main__":
    smoke_test_cli()
