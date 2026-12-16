import json
import os
import tempfile
from pathlib import Path


def atomic_write_json(target: Path, data: dict | list) -> None:
    """Write JSON atomically using a same-directory temp file and os.replace."""
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"

    fd, tmp_name = tempfile.mkstemp(
        dir=target.parent,
        prefix=f".{target.stem}_",
        suffix=".tmp",
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, target)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    snapshot = Path("./data/prices_snapshot.json")
    atomic_write_json(snapshot, {"sku": "SKU-101", "price": 47.50, "currency": "USD"})
    print("Saved bytes:", snapshot.stat().st_size)
