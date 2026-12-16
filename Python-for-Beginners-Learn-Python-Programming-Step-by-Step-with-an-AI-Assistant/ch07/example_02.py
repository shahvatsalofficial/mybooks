# try_else_finally.py — Clean separation of risky call vs success path
def divide_minutes(total: int, days: int) -> float | None:
    """Divide total minutes by active days with explicit else/finally."""
    try:
        avg = total / days
    except ZeroDivisionError:
        print("Cannot compute average for 0 days.")
        return None
    else:
        print(f"Computed daily average: {avg:.1f}m")
        return avg
    finally:
        print("Average calculation step finished.")


divide_minutes(120, 4)
divide_minutes(120, 0)
