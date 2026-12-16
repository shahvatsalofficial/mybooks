# break_continue_demo.py — Skipping invalid data and stopping early
raw_minutes = [15, -5, 30, 999, 40]

for m in raw_minutes:
    if m < 0:
        continue  # Skip corrupt negative entry
    if m > 300:
        print(f"Stopping: unrealistic value {m} detected.")
        break
    print(f"Accepted session: {m} mins")
