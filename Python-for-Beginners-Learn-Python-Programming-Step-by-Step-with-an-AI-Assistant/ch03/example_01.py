# classify_session.py — Multi-branch decision logic
minutes = 45
streak_days = 4

if minutes <= 0:
    badge = "Invalid duration"
elif minutes >= 60 and streak_days >= 3:
    badge = "Deep Focus + Streak Bonus"
elif minutes >= 30:
    badge = "Solid Daily Session"
else:
    badge = "Quick Warmup"

print(f"Duration: {minutes}m | Streak: {streak_days}d -> {badge}")
