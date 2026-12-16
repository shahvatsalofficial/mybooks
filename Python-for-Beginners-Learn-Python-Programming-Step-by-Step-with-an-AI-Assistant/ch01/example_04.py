# pybuddy_interactive.py — Interactive Quick Win
from datetime import date

learner = input("Enter your first name: ").strip()
minutes_raw = input("Daily Python goal (minutes): ").strip()

print(f"\nWelcome, {learner}!")
print(f"Logged for {date.today().isoformat()}: {minutes_raw} min/day.")
