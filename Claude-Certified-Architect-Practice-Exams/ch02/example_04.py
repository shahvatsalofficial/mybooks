import json

def validate_payload(raw: str, required: set[str]) -> tuple[bool, str]:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return False, f"Invalid JSON at pos {exc.pos}: {exc.msg}"
    missing = sorted(required - set(data.keys()))
    if missing:
        return False, f"Missing required keys: {', '.join(missing)}"
    return True, "OK"

print(validate_payload('{"status": "ok"}', {"status", "ticket_id"}))
