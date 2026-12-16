# stream_lines.py — Memory-safe line-by-line file scanning
from pathlib import Path

log_file = Path("data") / "study_notes.txt"
if log_file.exists():
    with log_file.open("r", encoding="utf-8") as f:
        matches = [line.strip() for line in f if "JSON" in line]
    print("Matching lines:", len(matches))
