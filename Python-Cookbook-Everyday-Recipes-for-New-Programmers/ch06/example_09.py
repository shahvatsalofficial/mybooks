import time
from pathlib import Path


def clear_if_stale(lock_path: Path, max_age_seconds: int = 1800) -> bool:
    if not lock_path.exists():
        return False
    age = time.time() - lock_path.stat().st_mtime
    if age > max_age_seconds:
        lock_path.unlink(missing_ok=True)
        return True
    return False
