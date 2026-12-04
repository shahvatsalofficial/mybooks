def evaluate_chaos_abort(telemetry: dict[str, float], limits: dict[str, float]) -> tuple[bool, list[str]]:
    reasons: list[str] = []
    if telemetry["affected_pct"] > limits["max_blast_radius_pct"]:
        reasons.append(f"Blast radius {telemetry['affected_pct']}% exceeds {limits['max_blast_radius_pct']}%")
    if telemetry["error_rate_pct"] > limits["max_error_rate_pct"]:
        reasons.append(f"Error rate {telemetry['error_rate_pct']}% exceeds {limits['max_error_rate_pct']}%")
    if telemetry["p99_ms"] > limits["max_p99_ms"]:
        reasons.append(f"p99 latency {telemetry['p99_ms']}ms exceeds {limits['max_p99_ms']}ms")
    return (len(reasons) > 0), reasons
