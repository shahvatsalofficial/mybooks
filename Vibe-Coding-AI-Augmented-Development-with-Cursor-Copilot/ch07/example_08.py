# vibeguard_debug/log_correlator.py (Part 4: Prompt Packet Renderer)
def render_correlation_packet(
    trace_id: str, events: list[LogEvent], exc_summary: str
) -> str:
    header = f"TRACE_ID: {trace_id}\nEXCEPTION: {exc_summary}\nTIMELINE:"
    rows = [
        f"- [{ev.timestamp}] {ev.level}: {ev.message}"
        for ev in events
    ]
    return "\n".join([header, *rows])
