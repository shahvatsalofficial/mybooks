# storage.py — Load and save pybuddy sessions as JSON
import json
from pathlib import Path

DEFAULT_PATH = Path("data") / "sessions.json"


def load_sessions(path: Path = DEFAULT_PATH) -> list[dict]:
    """Load sessions from JSON, returning an empty list if missing."""
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_sessions(sessions: list[dict], path: Path = DEFAULT_PATH) -> None:
    """Save sessions list to JSON with readable 2-space indentation."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(sessions, f, indent=2)


if __name__ == "__main__":
    sample = [{"topic": "JSON I/O", "minutes": 40, "done": True}]
    save_sessions(sample)
    loaded = load_sessions()
    print(f"Reloaded {len(loaded)} session(s): {loaded[0]['topic']}")
