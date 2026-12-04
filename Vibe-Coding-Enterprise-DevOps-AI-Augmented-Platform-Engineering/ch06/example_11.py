limits = {"max_blast_radius_pct": 5.0, "max_error_rate_pct": 1.5, "max_p99_ms": 800.0}
live_ok = {"affected_pct": 4.0, "error_rate_pct": 0.4, "p99_ms": 420.0}
live_bad = {"affected_pct": 4.0, "error_rate_pct": 2.4, "p99_ms": 950.0}
print("Healthy:", evaluate_chaos_abort(live_ok, limits))
print("Breach:", evaluate_chaos_abort(live_bad, limits))
