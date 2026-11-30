# recipe_7_5_verify.py
from vibeguard_debug.log_correlator import LogEvent
from recipe_7_5_log_anomaly_scorer import score_trace_anomalies

sample = [
    LogEvent("2026-05-01T10:00:00Z", "INFO", "tr-9", "db_query", {"duration_ms": 1420}),
    LogEvent("2026-05-01T10:00:01Z", "INFO", "tr-9", "cache_hit", {"duration_ms": 4}),
    LogEvent("2026-05-01T10:00:02Z", "ERROR", "tr-9", "timeout", {"duration_ms": 2001}),
]
for pts, ev in score_trace_anomalies(sample):
    print(f"score={pts} level={ev.level} msg={ev.message}")
