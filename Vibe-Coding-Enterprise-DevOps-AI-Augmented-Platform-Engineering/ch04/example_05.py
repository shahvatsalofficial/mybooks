SENSITIVE_KEYS = {"authorization", "password", "secret", "token", "api_key"}


def scrub_record(record: dict[str, Any]) -> dict[str, Any]:
    sanitized: dict[str, Any] = {}
    for key, val in record.items():
        if key.lower() in SENSITIVE_KEYS:
            sanitized[key] = "[REDACTED_KEY]"
        elif isinstance(val, dict):
            sanitized[key] = scrub_record(val)
        elif isinstance(val, str):
            sanitized[key] = scrub_text(val)
        else:
            sanitized[key] = val
    return sanitized
