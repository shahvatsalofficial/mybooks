def check_streamable_headers(headers: dict[str, str], is_init: bool) -> list[str]:
    norm = {k.lower(): v for k, v in headers.items()}
    errors: list[str] = []
    accept = norm.get("accept", "")
    if "application/json" not in accept or "text/event-stream" not in accept:
        errors.append("Accept must include application/json and text/event-stream")
    if not is_init and not norm.get("mcp-session-id"):
        errors.append("Missing Mcp-Session-Id on post-initialize request")
    if norm.get("mcp-protocol-version", "") < "2025-03-26":
        errors.append("Unsupported or missing MCP-Protocol-Version")
    return errors

sample = {"Accept": "application/json, text/event-stream", "Mcp-Session-Id": "s-91", "MCP-Protocol-Version": "2025-06-18"}
print(check_streamable_headers(sample, is_init=False))
