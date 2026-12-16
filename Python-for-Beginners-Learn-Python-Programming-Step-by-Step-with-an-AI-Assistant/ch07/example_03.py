# validation.py — Failing fast with raise ValueError
def create_validated_session(topic: str, minutes: int) -> dict:
    """Create a session dict or raise ValueError on invalid inputs."""
    clean_topic = topic.strip()
    if not clean_topic:
        raise ValueError("Topic cannot be empty.")
    if minutes <= 0 or minutes > 720:
        raise ValueError(f"Minutes must be between 1 and 720, got {minutes}.")
    return {"topic": clean_topic, "minutes": minutes}


print(create_validated_session("  Testing ", 45))
try:
    create_validated_session("Loops", -10)
except ValueError as err:
    print("Caught validation error:", err)
