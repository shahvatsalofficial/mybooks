# csv_export.py — Writing and reading CSV with DictWriter and DictReader
import csv
from pathlib import Path

csv_path = Path("data") / "sessions.csv"
csv_path.parent.mkdir(parents=True, exist_ok=True)

rows = [
    {"topic": "Files, JSON, and CSV", "minutes": 45},
    {"topic": "Pathlib Basics", "minutes": 25},
]

with csv_path.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["topic", "minutes"])
    writer.writeheader()
    writer.writerows(rows)

with csv_path.open("r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    total = sum(int(row["minutes"]) for row in reader)
    print(f"CSV verified -> total minutes: {total}")
