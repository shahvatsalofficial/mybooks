# path_basics.py — Cross-platform path handling with pathlib
from pathlib import Path

data_dir = Path("data")
data_dir.mkdir(parents=True, exist_ok=True)

log_file = data_dir / "notes.txt"
print("Relative path:", log_file)
print("Absolute path:", log_file.resolve())
print("Parent folder:", log_file.parent)
