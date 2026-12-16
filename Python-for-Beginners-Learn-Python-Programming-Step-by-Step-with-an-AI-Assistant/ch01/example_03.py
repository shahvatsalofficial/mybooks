# pybuddy_hello.py — Quick Win: System & Goal Banner
from datetime import date
import platform

learner_name = "Maya"
daily_goal_minutes = 30
today_str = date.today().isoformat()

print("=" * 42)
print("  PYBUDDY STUDIO - ENVIRONMENT READY")
print("=" * 42)
print(f"Learner : {learner_name}")
print(f"Date    : {today_str}")
print(f"Platform: {platform.system()} ({platform.python_version()})")
print(f"Target  : {daily_goal_minutes} minutes of Python today")
print("=" * 42)
