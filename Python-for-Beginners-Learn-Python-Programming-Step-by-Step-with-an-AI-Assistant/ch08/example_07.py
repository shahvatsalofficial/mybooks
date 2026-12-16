# proj07_ext_inventory.py — Summarize file extensions with Counter
from collections import Counter
from pathlib import Path


def count_extensions(filenames: list[str]) -> dict[str, int]:
    """Count file extensions normalized to lowercase."""
    exts = [Path(name).suffix.lower() or "<no_ext>" for name in filenames]
    return dict(Counter(exts))


files = ["notes.txt", "app.py", "data.JSON", "README", "test_app.py"]
print("Extension summary:", count_extensions(files))
