# proj_combined_stretch.py
import csv
import io
from datetime import date


def csv_to_digest(csv_text: str) -> str:
    """Parse topic,minutes CSV text and build a summary digest."""
    rows = [{"topic": r["topic"], "minutes": int(r["minutes"])} for r in csv.DictReader(io.StringIO(csv_text))]
    total = sum(r["minutes"] for r in rows)
    top = max(rows, key=lambda r: r["minutes"])
    return f"Digest ({date.today().isoformat()}): {len(rows)} topics, {total}m | Top: {top['topic']}"


print(csv_to_digest("topic,minutes\nAPIs,40\nPytest,55\n"))
