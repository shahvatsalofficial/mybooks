def negotiate_capabilities(client_caps: set[str], server_resp: dict) -> dict[str, bool]:
    result = server_resp.get("result", {})
    server_caps = set(result.get("capabilities", {}).keys())
    agreed = sorted(client_caps & server_caps)
    return {
        "protocol_ok": bool(result.get("protocolVersion")),
        "tools_enabled": "tools" in agreed,
        "resources_enabled": "resources" in agreed,
        "prompts_enabled": "prompts" in agreed,
    }

srv = {"result": {"protocolVersion": "2025-06-18", "capabilities": {"tools": {"listChanged": True}, "logging": {}}}}
print(negotiate_capabilities({"tools", "resources", "roots"}, srv))
