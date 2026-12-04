def evaluate_chaos_with_ttl(
    telemetry: dict[str, float], limits: dict[str, float], elapsed_sec: int, max_ttl_sec: int = 300
) -> tuple[bool, list[str]]:
    abort, reasons = evaluate_chaos_abort(telemetry, limits)
    if elapsed_sec > max_ttl_sec:
        abort = True
        reasons.append(f"Elapsed {elapsed_sec}s exceeds TTL {max_ttl_sec}s")
    return abort, reasons

t_ok = {"affected_pct": 3.0, "error_rate_pct": 0.2, "p99_ms": 300.0}
lim = {"max_blast_radius_pct": 5.0, "max_error_rate_pct": 1.5, "max_p99_ms": 800.0}
print(evaluate_chaos_with_ttl(t_ok, lim, 320))
