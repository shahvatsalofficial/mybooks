# any_all_demo.py — Checking conditions across a whole list cleanly
durations = [25, 45, 30, 65]

all_valid = all(m >= 15 for m in durations)
has_deep_work = any(m >= 60 for m in durations)
print(f"All >=15m: {all_valid} | Any >=60m: {has_deep_work}")
