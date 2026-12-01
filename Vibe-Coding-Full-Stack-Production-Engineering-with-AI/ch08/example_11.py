def evaluate_canary(
    baseline: RevisionMetrics, canary: RevisionMetrics, max_error_rate: float = 0.01
) -> tuple[str, list[str]]:
    """Decide PROMOTE or ROLLBACK by comparing canary SLIs to baseline."""
    reasons: list[str] = []
    if canary.requests < 50:
        return ("HOLD", ["Insufficient canary sample size (< 50 requests)"])
    err_rate = canary.errors_5xx / canary.requests
    if err_rate > max_error_rate:
        reasons.append(f"5xx rate {err_rate:.2%} exceeds {max_error_rate:.2%}")
    if canary.p99_ms > baseline.p99_ms * 1.5:
        reasons.append(f"p99 {canary.p99_ms:.0f}ms > 1.5x baseline ({baseline.p99_ms:.0f}ms)")
    return ("ROLLBACK", reasons) if reasons else ("PROMOTE", [])
