import time
from pathlib import Path


def scan_changes(
    folder: Path,
    known: dict[Path, tuple[int, int]],
) -> list[tuple[str, Path]]:
    events: list[tuple[str, Path]] = []
    current: dict[Path, tuple[int, int]] = {}

    for item in sorted(folder.glob("*.txt")):
        if not item.is_file():
            continue
        stat = item.stat()
        fingerprint = (stat.st_mtime_ns, stat.st_size)
        current[item] = fingerprint
        if item not in known:
            events.append(("CREATED", item))
        elif known[item] != fingerprint:
            events.append(("MODIFIED", item))

    for old_path in sorted(set(known) - set(current)):
        events.append(("DELETED", old_path))

    known.clear()
    known.update(current)
    return events


if __name__ == "__main__":
    inbox = Path("./sandbox_inbox")
    inbox.mkdir(exist_ok=True)
    state: dict[Path, tuple[int, int]] = {}

    (inbox / "batch_01.txt").write_text("SKU-101,49.99\n", encoding="utf-8")
    print("Tick 1:", [(e, p.name) for e, p in scan_changes(inbox, state)])

    time.sleep(0.05)
    (inbox / "batch_01.txt").write_text("SKU-101,44.99\n", encoding="utf-8")
    print("Tick 2:", [(e, p.name) for e, p in scan_changes(inbox, state)])
