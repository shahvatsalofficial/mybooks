import re

TRACEPARENT_RE = re.compile(r"^00-[0-9a-f]{32}-[0-9a-f]{16}-[0-9a-f]{2}$")

def attach_trace_context(envelope: dict, traceparent: str) -> dict:
    if not TRACEPARENT_RE.match(traceparent):
        raise ValueError(f"Invalid W3C traceparent header: {traceparent}")
    enriched = dict(envelope)
    enriched["traceparent"] = traceparent
    return enriched
