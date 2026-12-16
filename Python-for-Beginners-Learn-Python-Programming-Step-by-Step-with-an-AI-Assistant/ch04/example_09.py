# math_helpers.py
def percent_of_goal(completed: int, goal: int) -> float:
    """Calculate percentage progress toward a positive integer goal."""
    if goal <= 0:
        return 0.0
    return (completed / goal) * 100


def format_progress(completed: int, goal: int) -> str:
    """Format completed vs goal minutes with percentage."""
    pct = percent_of_goal(completed, goal)
    return f"{completed}/{goal} mins ({pct:.1f}%)"


if __name__ == "__main__":
    print(format_progress(30, 60))
