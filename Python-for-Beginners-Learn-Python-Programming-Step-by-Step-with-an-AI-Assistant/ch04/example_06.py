# records.py — Reusable data helpers for pybuddy
def make_session(topic: str, minutes: int) -> dict:
    """Build a normalized study session dictionary."""
    return {"topic": topic.strip(), "minutes": minutes}


def summarize_minutes(sessions: list[dict]) -> int:
    """Return total minutes across all session dictionaries."""
    return sum(item["minutes"] for item in sessions)


if __name__ == "__main__":
    sample = [make_session("Modules", 40), make_session("Scope", 25)]
    print("Self-test total:", summarize_minutes(sample))
