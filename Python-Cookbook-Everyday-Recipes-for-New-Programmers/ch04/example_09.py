def parse_retry_after(headers: dict[str, str], default_delay: float) -> float:
    raw = headers.get("Retry-After")
    if raw and raw.isdigit():
        return min(float(raw), 30.0)
    return default_delay
