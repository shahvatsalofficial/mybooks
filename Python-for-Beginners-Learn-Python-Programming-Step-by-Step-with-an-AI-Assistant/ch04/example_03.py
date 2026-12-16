# kwargs_demo.py — Self-documenting keyword calls
def create_goal(topic: str, minutes: int = 30, daily: bool = True) -> dict:
    """Create a study goal dictionary with sensible defaults."""
    return {"topic": topic, "minutes": minutes, "daily": daily}


g1 = create_goal(topic="APIs", minutes=45, daily=False)
g2 = create_goal(topic="Testing")
print("Goal 1:", g1)
print("Goal 2:", g2)
