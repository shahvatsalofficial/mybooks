# stat_check.py — Guarding against empty files before json.load()
import json
from pathlib import Path


def read_json_safe(path: Path) -> list[dict]:
    """Read a JSON list, returning [] if missing or zero bytes."""
    if not path.exists() or path.stat().st_size == 0:
        return []
    return json.loads(path.read_text(encoding="utf-8"))


missing = Path("data") / "does_not_exist.json"
print("Safe load result:", read_json_safe(missing))
