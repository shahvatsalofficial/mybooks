from datetime import datetime, timezone
from pathlib import Path
import json
import os
import tempfile


def load_watchlist(path: Path) -> list[dict[str, str | float]]:
    items: list[dict[str, str | float]] = []
    if not path.exists():
        return items
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if not text or text.startswith("#"):
                continue
            sku, target_str, url = [part.strip() for part in text.split("|")]
            items.append({"sku": sku, "target_price": float(target_str), "url": url})
    return items


def save_snapshot(store_dir: Path, records: list[dict]) -> Path:
    store_dir.mkdir(parents=True, exist_ok=True)
    target = store_dir / "latest_snapshot.json"
    envelope = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "count": len(records),
        "items": records,
    }
    fd, tmp_name = tempfile.mkstemp(dir=store_dir, suffix=".tmp")
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(envelope, handle, indent=2)
        os.replace(tmp_path, target)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    return target


if __name__ == "__main__":
    wl = Path("./pricewatch_data/watchlist.txt")
    wl.parent.mkdir(parents=True, exist_ok=True)
    wl.write_text("MECH-KB | 89.00 | https://example.com/kb\n", encoding="utf-8")
    loaded = load_watchlist(wl)
    saved_to = save_snapshot(wl.parent, loaded)
    print(f"Loaded {len(loaded)} items -> {saved_to.name}")
