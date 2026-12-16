# proj10_daily_digest.py — Aggregate study sessions into a summary report
from datetime import date


def build_digest(sessions: list[dict]) -> str:
    """Summarize total sessions, minutes, and top topic."""
    if not sessions:
        return f"[{date.today().isoformat()}] No sessions logged."
    total_mins = sum(s["minutes"] for s in sessions)
    top = max(sessions, key=lambda s: s["minutes"])
    return (
        f"Digest ({date.today().isoformat()}): {len(sessions)} sessions, "
        f"{total_mins} mins total | Top: {top['topic']} ({top['minutes']}m)"
    )


logs = [{"topic": "Files", "minutes": 35}, {"topic": "Testing", "minutes": 50}]
print(build_digest(logs))
