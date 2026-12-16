# multi_return.py — Unpacking multiple return values from a function
def session_stats(minutes_list: list[int]) -> tuple[int, float]:
    """Return (total_minutes, average_minutes) for a list of durations."""
    if not minutes_list:
        return 0, 0.0
    total = sum(minutes_list)
    avg = total / len(minutes_list)
    return total, avg


total_m, avg_m = session_stats([30, 45, 60])
print(f"Total: {total_m}m | Average: {avg_m:.1f}m")
