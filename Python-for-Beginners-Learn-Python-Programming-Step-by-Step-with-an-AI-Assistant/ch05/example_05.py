# glob_demo.py — Listing matching files deterministically
from pathlib import Path

sample_dir = Path("data")
json_files = sorted(sample_dir.glob("*.json")) if sample_dir.exists() else []
print("Discovered JSON files:", [p.name for p in json_files])
