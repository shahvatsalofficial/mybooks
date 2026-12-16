# dict_and_range.py — Iterating over dictionary pairs and fixed ranges
weekly_plan = {"Mon": 30, "Tue": 45, "Wed": 0, "Thu": 60, "Fri": 30}

for day, mins in weekly_plan.items():
    status = "Rest" if mins == 0 else f"{mins}m"
    print(f"{day}: {status}")

for round_num in range(1, 4):
    print(f"Pomodoro sprint {round_num}")
