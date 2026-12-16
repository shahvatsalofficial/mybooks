# func_basics.py — Pure function with type hints and docstring
def format_duration(minutes: int) -> str:
    """Convert total minutes into an hours-and-minutes label."""
    hours = minutes // 60
    rem_mins = minutes % 60
    return f"{hours}h {rem_mins:02d}m"


print(format_duration(135))
print(format_duration(45))
