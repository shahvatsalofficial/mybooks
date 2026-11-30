def validate_jsonrpc(msg: dict) -> tuple[bool, str]:
    if msg.get("jsonrpc") != "2.0":
        return False, "Missing or invalid jsonrpc version"
    if "method" in msg:
        if not isinstance(msg["method"], str) or not msg["method"]:
            return False, "Method must be a non-empty string"
        return True, "notification" if "id" not in msg else "request"
    has_res, has_err = "result" in msg, "error" in msg
    if "id" not in msg or has_res == has_err:
        return False, "Response needs id and exactly one of result/error"
    return True, "response"

print(validate_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}))
