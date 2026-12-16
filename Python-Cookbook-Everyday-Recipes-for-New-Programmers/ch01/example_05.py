import os
import tempfile
from pathlib import Path


def transform_watchlist(src: Path, dst: Path, discount_pct: float) -> tuple[int, int]:
    """Read raw 'SKU,price' lines, apply discount, and write clean CSV atomically."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    kept = 0
    skipped = 0

    fd, tmp_name = tempfile.mkstemp(dir=dst.parent, suffix=".tmp")
    tmp_path = Path(tmp_name)
    try:
        with (
            src.open("r", encoding="utf-8") as reader,
            os.fdopen(fd, "w", encoding="utf-8", newline="\n") as writer,
        ):
            writer.write("sku,original_price,discounted_price\n")
            for line in reader:
                parts = [p.strip() for p in line.split(",")]
                if len(parts) != 2 or not parts[0]:
                    skipped += 1
                    continue
                try:
                    price = float(parts[1])
                except ValueError:
                    skipped += 1
                    continue
                discounted = round(price * (1 - discount_pct / 100), 2)
                writer.write(f"{parts[0]},{price:.2f},{discounted:.2f}\n")
                kept += 1
        os.replace(tmp_path, dst)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    return kept, skipped


if __name__ == "__main__":
    raw = Path("./sandbox_raw.txt")
    raw.write_text("SKU-101, 100.00\nBAD_LINE\nSKU-204, 40.00\n", encoding="utf-8")
    out = Path("./data/clean_watchlist.csv")
    kept_count, skipped_count = transform_watchlist(raw, out, discount_pct=15.0)
    print(f"Kept={kept_count}, Skipped={skipped_count}")
    print(out.read_text(encoding="utf-8").strip())
