# args_and_lambda.py — Variadic *args and sorting with a lambda key
def sum_sessions(*minutes: int) -> int:
    """Sum any number of session durations passed as arguments."""
    return sum(minutes)


records = [{"topic": "Loops", "mins": 45}, {"topic": "Setup", "mins": 15}]
by_duration = sorted(records, key=lambda r: r["mins"], reverse=True)

print("Variadic sum:", sum_sessions(20, 35, 40))
print("Longest first:", [r["topic"] for r in by_duration])
