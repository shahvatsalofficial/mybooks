# interactive_collector.py
entries = []

while True:
    raw = input("Enter minutes (or 'done'): ").strip().lower()
    if raw == "done":
        break
    if not raw.isdigit():
        print("Please enter a positive whole number.")
        continue
    entries.append(int(raw))

print(f"Recorded {len(entries)} sessions totaling {sum(entries)} minutes.")
