# task_json.py
import json
from pathlib import Path

tasks_file = Path("data") / "tasks.json"
tasks_file.parent.mkdir(parents=True, exist_ok=True)

tasks = [
    {"task": "Read Chapter 5", "done": True},
    {"task": "Build CSV exporter", "done": False},
]

with tasks_file.open("w", encoding="utf-8") as f:
    json.dump(tasks, f, indent=2)

with tasks_file.open("r", encoding="utf-8") as f:
    loaded = json.load(f)

pending = [t["task"] for t in loaded if not t["done"]]
print("Pending tasks:", pending)
