from datetime import datetime, timezone
from pathlib import Path
import shutil


def backup_with_rotation(source: Path, backup_dir: Path, keep: int = 3) -> Path:
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    dest = backup_dir / f"{source.stem}_{stamp}{source.suffix}"
    shutil.copy2(source, dest)

    backups = sorted(
        backup_dir.glob(f"{source.stem}_*{source.suffix}"),
        key=lambda p: p.stat().st_mtime_ns,
        reverse=True,
    )
    for stale in backups[keep:]:
        stale.unlink()
    return dest
