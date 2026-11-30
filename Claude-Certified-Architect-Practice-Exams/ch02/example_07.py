# Stretch Solution
def validate_with_enum(raw: str) -> tuple[bool, str]:
    ok, msg = validate_payload(raw, {"route", "urgent"})
    if not ok:
        return False, f"Fix JSON error and retry: {msg}"
    data = json.loads(raw)
    if data["route"] not in {"billing", "identity", "docs"}:
        return False, "Retry: route must be billing, identity, or docs."
    return True, "VALID"

print(validate_with_enum('{"route": "unknown", "urgent": false}'))
