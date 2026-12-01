def require_idempotency_key(headers: dict[str, str]) -> str | dict[str, object]:
    """Extract Idempotency-Key case-insensitively or return RFC 7807 error."""
    normalized = {k.lower(): v.strip() for k, v in headers.items()}
    key = normalized.get("idempotency-key", "")
    if not key:
        return {
            "type": "urn:err:missing-idempotency-key",
            "title": "Missing Idempotency-Key",
            "status": 400,
            "detail": "Header Idempotency-Key is required for this mutation.",
        }
    return key
