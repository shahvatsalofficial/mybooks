from pathlib import Path
from typing import Iterator


def iter_clean_lines(path: Path) -> Iterator[str]:
    """Yield stripped, non-comment lines from a UTF-8 text file."""
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line_num, raw_line in enumerate(handle, start=1):
            cleaned = raw_line.strip()
            if not cleaned or cleaned.startswith("#"):
                continue
            yield f"{line_num}:{cleaned}"


if __name__ == "__main__":
    watchlist = Path("./sandbox_watchlist.txt")
    watchlist.write_text(
        "# Weekly price targets\n\n  SKU-101, 49.99 \nSKU-204, 19.50\n",
        encoding="utf-8",
    )
    for entry in iter_clean_lines(watchlist):
        print(entry)
