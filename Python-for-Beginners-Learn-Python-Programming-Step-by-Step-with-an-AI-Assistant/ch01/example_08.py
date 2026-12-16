# study_card_stretch.py
from datetime import date

topic = input("Topic: ").strip()
hours = int(input("Hours per week: ").strip())
total_minutes = hours * 60

print(f"[{date.today().isoformat()}] {topic}: {hours} hrs ({total_minutes} mins/week)")
