# vibeguard_debug/log_correlator.py (Part 3: Correlation & Windowing)
def correlate_by_trace_id(
    lines: list[str], target_trace_id: str, limit: int = 12
) -> list[LogEvent]:
    matched: list[LogEvent] = []
    for line in lines:
        event = parse_log_line(line)
        if event is not None and event.trace_id == target_trace_id:
            matched.append(event)
    matched.sort(key=lambda ev: ev.timestamp)
    return matched[-limit:]
