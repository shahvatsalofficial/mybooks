# safe_parsing.py — Narrow try/except blocks with else
import json


def parse_positive_int(raw: str) -> int | None:
    """Parse a positive integer string, returning None if invalid."""
    try:
        value = int(raw.strip())
    except ValueError:
        return None
    if value <= 0:
        return None
    return value


def safe_load_json(raw_text: str) -> list[dict]:
    """Parse JSON text safely, returning [] if corrupt."""
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        print(f"Warning: corrupt JSON ({exc.msg}); using empty list.")
        return []
    return data if isinstance(data, list) else []


print("parse('45'):", parse_positive_int("45"))
print("parse('abc'):", parse_positive_int("abc"))
print("load('{bad'):", safe_load_json("{bad"))
