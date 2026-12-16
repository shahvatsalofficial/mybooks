# export_helper.py
import csv
import json
from pathlib import Path


def export_csv(json_path: Path, csv_path: Path) -> int:
    """Export JSON session records to a CSV file and return row count."""
    with json_path.open("r", encoding="utf-8") as jf:
        sessions = json.load(jf)
    if not sessions:
        return 0
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", encoding="utf-8", newline="") as cf:
        writer = csv.DictWriter(cf, fieldnames=list(sessions[0].keys()))
        writer.writeheader()
        writer.writerows(sessions)
    return len(sessions)


count = export_csv(Path("data") / "sessions.json", Path("data") / "out.csv")
print(f"Exported {count} row(s).")
