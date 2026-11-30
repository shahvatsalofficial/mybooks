import json, sys

def check_pretool_hook(raw_stdin: str) -> int:
    event = json.loads(raw_stdin)
    cmd = event.get("tool_input", {}).get("command", "")
    blocked = ("rm -rf /", "DROP TABLE", "git push --force")
    if any(token in cmd for token in blocked):
        sys.stderr.write(f"Blocked unsafe command: {cmd}\n")
        return 2
    return 0
