# solution_build_ch07.py
from vibeguard_debug.log_correlator import LogEvent

def filter_error_windows(events: list[LogEvent], window: int = 3) -> list[LogEvent]:
    keep_indices: set[int] = set()
    for idx, ev in enumerate(events):
        if ev.level.upper() == "ERROR":
            start = max(0, idx - window)
            keep_indices.update(range(start, idx + 1))
    return [events[i] for i in sorted(keep_indices)]
