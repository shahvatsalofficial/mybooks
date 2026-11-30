# recipe_7_5_log_anomaly_scorer.py
from vibeguard_debug.log_correlator import LogEvent

def score_trace_anomalies(
    events: list[LogEvent], latency_ms_limit: float = 500.0
) -> list[tuple[int, LogEvent]]:
    scored: list[tuple[int, LogEvent]] = []
    for ev in events:
        score = 3 if ev.level.upper() in {"ERROR", "CRITICAL"} else 0
        lat = ev.payload.get("duration_ms", 0)
        if isinstance(lat, (int, float)) and lat > latency_ms_limit:
            score += 2
        if score > 0:
            scored.append((score, ev))
    return sorted(scored, key=lambda item: item[0], reverse=True)
