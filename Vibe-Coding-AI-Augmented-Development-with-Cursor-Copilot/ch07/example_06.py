# vibeguard_debug/log_correlator.py (Part 2: Safe NDJSON Parser)
def parse_log_line(raw_line: str) -> LogEvent | None:
    text = raw_line.strip()
    if not text.startswith("{"):
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return None
    tid = str(data.get("trace_id", ""))
    if not tid:
        return None
    return LogEvent(str(data.get("ts", "")), str(data.get("level", "INFO")), tid, str(data.get("msg", "")), data)
