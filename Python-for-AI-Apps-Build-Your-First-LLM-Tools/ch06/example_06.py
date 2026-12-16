seen_calls: set[tuple[str, str]] = set()
key = (call.name, call.arguments_json)
if key in seen_calls:
    raise RuntimeError(f"Duplicate tool call detected: {key}")
seen_calls.add(key)
