# pybuddy_menu.py — Safe while-True menu with explicit break
sessions = []

while True:
    cmd = input("Command [add / list / quit]: ").strip().lower()
    if cmd == "quit":
        print("Goodbye from pybuddy.")
        break
    elif cmd == "add":
        topic = input("Topic: ").strip()
        mins = int(input("Minutes: ").strip())
        sessions.append({"topic": topic, "minutes": mins})
        print(f"Saved: {topic} ({mins}m)")
    elif cmd == "list":
        print(f"Total sessions: {len(sessions)}")
    else:
        print("Unknown command. Try add, list, or quit.")
