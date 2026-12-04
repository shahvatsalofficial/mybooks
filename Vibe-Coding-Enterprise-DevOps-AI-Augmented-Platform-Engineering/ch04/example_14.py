REQUIRED_LOG_KEYS = {"timestamp", "level", "service", "trace_id", "span_id", "message"}


def validate_log_event(event: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    missing = sorted(REQUIRED_LOG_KEYS - set(event.keys()))
    if missing:
        errors.append(f"Missing required log keys: {missing}")
    trace_id = str(event.get("trace_id", ""))
    if trace_id and len(trace_id) != 32:
        errors.append(f"Invalid W3C trace_id length: {len(trace_id)}")
    return errors
