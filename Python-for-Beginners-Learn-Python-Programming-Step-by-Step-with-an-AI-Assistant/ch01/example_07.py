# study_card.py
from datetime import date

topic = input("Topic: ").strip()
hours = input("Hours per week: ").strip()

print("-" * 30)
print(f"Date  : {date.today().isoformat()}")
print(f"Topic : {topic}")
print(f"Target: {hours} hrs/week")
print("-" * 30)
