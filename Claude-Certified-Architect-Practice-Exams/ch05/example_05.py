def validate_http_post(headers: dict[str, str], allowed_origins: set[str]) -> list[str]:
    norm = {k.lower(): v for k, v in headers.items()}
    issues: list[str] = []
    if "application/json" not in norm.get("content-type", ""):
        issues.append("Content-Type must be application/json")
    origin = norm.get("origin")
    if origin and origin not in allowed_origins:
        issues.append(f"Untrusted Origin: {origin}")
    if "mcp-session-id" not in norm:
        issues.append("Missing Mcp-Session-Id header")
    return issues
