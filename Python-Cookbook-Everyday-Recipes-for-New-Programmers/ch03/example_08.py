import csv
import json
from pathlib import Path


def json_lines_to_csv(jsonl_path: Path, csv_path: Path) -> int:
    count = 0
    with (
        jsonl_path.open("r", encoding="utf-8") as src,
        csv_path.open("w", encoding="utf-8", newline="") as dst,
    ):
        writer = csv.DictWriter(dst, fieldnames=["id", "name", "price"])
        writer.writeheader()
        for line in src:
            text = line.strip()
            if not text:
                continue
            obj = json.loads(text)
            writer.writerow(
                {
                    "id": obj.get("id", ""),
                    "name": obj.get("name", ""),
                    "price": obj.get("price", 0.0),
                }
            )
            count += 1
    return count
