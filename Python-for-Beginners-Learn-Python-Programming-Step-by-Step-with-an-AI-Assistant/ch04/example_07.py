# main.py — Entry point importing from records.py
from records import make_session, summarize_minutes

sessions = [
    make_session("  Functions ", 30),
    make_session("Type Hints", 25),
]
total = summarize_minutes(sessions)
print(f"Loaded {len(sessions)} sessions -> {total} total minutes")
