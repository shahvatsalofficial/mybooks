# nested_tags.py — Descriptive variable names in nested loops
sessions = [
    {"topic": "Loops", "tags": ["python", "flow"]},
    {"topic": "Setup", "tags": ["env", "python"]},
]

for session in sessions:
    for tag in session["tags"]:
        if tag == "flow":
            print(f"Matched 'flow' in: {session['topic']}")
