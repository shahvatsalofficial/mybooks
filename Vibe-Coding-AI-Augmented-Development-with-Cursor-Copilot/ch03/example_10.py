from pathlib import Path

def safe_purge_dir(target: Path, allowed_root: Path) -> list[Path]:
    resolved = target.resolve()
    root_resolved = allowed_root.resolve()
    if not resolved.is_relative_to(root_resolved) or resolved == root_resolved:
        raise ValueError(f"Refusing to purge outside {root_resolved}: {resolved}")
    removed = [p for p in resolved.glob("*.tmp") if p.is_file()]
    for item in removed:
        item.unlink()
    return removed
