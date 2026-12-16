# pybuddy_record.py — Modeling a study session with list, dict, and set
tags = ["python", "basics", "chapter-2", "basics"]
unique_tags = sorted(set(tags))

session = {
    "id": 101,
    "topic": "Dictionaries",
    "minutes": 40,
    "cost_usd": 0.0,
    "tags": unique_tags,
    "completed": True,
}

print(f"Session {session['id']}: {session['topic']}")
print(f"Unique tags ({len(session['tags'])}): {session['tags']}")
