# scope_demo.py — Passing state cleanly instead of mutating globals
def add_session(log: list[dict], topic: str, minutes: int) -> dict:
    """Create a session dict, append to log, and return the new entry."""
    entry = {"topic": topic, "minutes": minutes}
    log.append(entry)
    return entry


study_log: list[dict] = []
created = add_session(study_log, "Functions", 35)
print("Created:", created)
print("Log size:", len(study_log))
