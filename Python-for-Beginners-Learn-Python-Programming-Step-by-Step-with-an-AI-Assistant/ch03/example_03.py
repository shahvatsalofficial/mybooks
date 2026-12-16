# loop_sessions.py — Iterating with enumerate() and filtering
sessions = [
    {"topic": "Setup", "minutes": 20},
    {"topic": "Types", "minutes": 45},
    {"topic": "Loops", "minutes": 50},
]

total_long = 0
for idx, item in enumerate(sessions, start=1):
    if item["minutes"] >= 30:
        total_long += item["minutes"]
        print(f"{idx}. {item['topic']} ({item['minutes']}m) [Target Met]")
    else:
        print(f"{idx}. {item['topic']} ({item['minutes']}m) [Short]")

print("Total minutes in >=30m sessions:", total_long)
