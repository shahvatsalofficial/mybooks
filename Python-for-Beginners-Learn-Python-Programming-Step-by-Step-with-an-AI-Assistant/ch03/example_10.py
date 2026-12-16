# streak_counter.py
daily_logs = [30, 0, 45, 50, 20, 35, 0]
qualifying_days = 0
total_minutes = 0

for mins in daily_logs:
    total_minutes += mins
    if mins >= 30:
        qualifying_days += 1

print(f"Qualifying days (>=30m): {qualifying_days} / {len(daily_logs)}")
print(f"Total minutes studied  : {total_minutes}")
