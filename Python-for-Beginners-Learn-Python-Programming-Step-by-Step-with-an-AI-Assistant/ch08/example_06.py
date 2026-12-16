# proj06_csv_analyzer.py — Rank learners from CSV rows
import csv
import io

CSV_DATA = "name,score\nMaya,92\nLiam,85\nAsha,96\n"

reader = csv.DictReader(io.StringIO(CSV_DATA))
records = [{"name": r["name"], "score": int(r["score"])} for r in reader]
ranked = sorted(records, key=lambda r: r["score"], reverse=True)

for pos, student in enumerate(ranked, start=1):
    print(f"Rank {pos} - {student['name']}: {student['score']}")
