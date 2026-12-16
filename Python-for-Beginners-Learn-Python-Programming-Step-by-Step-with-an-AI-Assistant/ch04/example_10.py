# report.py
from math_helpers import format_progress

targets = [
    ("Variables", 45, 45),
    ("Loops", 30, 60),
    ("Modules", 15, 30),
]

for topic, done, goal in targets:
    print(f"{topic:<12} | {format_progress(done, goal)}")
