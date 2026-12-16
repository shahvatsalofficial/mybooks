# proj02_pomodoro_plan.py — Build a timestamped Pomodoro schedule
from datetime import datetime, timedelta


def build_schedule(start_hhmm: str, sprints: int = 3, work_mins: int = 25) -> list[str]:
    """Return formatted focus and break intervals starting from HH:MM."""
    current = datetime.strptime(start_hhmm, "%H:%M")
    plan = []
    for idx in range(1, sprints + 1):
        end = current + timedelta(minutes=work_mins)
        plan.append(f"Sprint {idx}: {current:%H:%M} - {end:%H:%M} (Focus)")
        current = end + timedelta(minutes=5)
    return plan


for line in build_schedule("18:00", sprints=3):
    print(line)
