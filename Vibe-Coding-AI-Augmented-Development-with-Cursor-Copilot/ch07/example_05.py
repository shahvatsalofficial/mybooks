# vibeguard_debug/log_correlator.py (Part 1: Event Model & Parser)
from dataclasses import dataclass
import json

@dataclass(frozen=True)
class LogEvent:
    timestamp: str
    level: str
    trace_id: str
    message: str
    payload: dict[str, object]
