# session_average.py
sessions = [
    {"topic": "Strings", "minutes": 30},
    {"topic": "Lists", "minutes": 45},
    {"topic": "Dicts", "minutes": 35},
]

total_mins = sum(s["minutes"] for s in sessions)
avg_mins = total_mins / len(sessions)
print(f"Total: {total_mins} mins | Average: {avg_mins:.1f} mins")
