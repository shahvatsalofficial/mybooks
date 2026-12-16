# text_io.py — Writing and reading UTF-8 text safely
from pathlib import Path

notes_path = Path("data") / "study_notes.txt"
notes_path.parent.mkdir(parents=True, exist_ok=True)

lines_to_write = [
    "2026-11-15 | Completed Chapter 5 pathlib\n",
    "2026-11-16 | Practiced JSON serialization\n",
]

with notes_path.open("w", encoding="utf-8") as f:
    f.writelines(lines_to_write)

with notes_path.open("r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, start=1):
        print(f"Line {line_num}: {line.strip()}")
