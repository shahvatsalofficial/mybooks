import json

def validate_json_response(
    text: str, stop_reason: str, required_keys: set[str]
) -> tuple[bool, dict | str]:
    if stop_reason == "max_tokens":
        return False, "Truncated output: stop_reason is max_tokens"
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        return False, f"Invalid JSON: {exc.msg}"
    missing = required_keys - set(data.keys()) if isinstance(data, dict) else required_keys
    if missing:
        return False, f"Missing keys: {sorted(missing)}"
    return True, data
