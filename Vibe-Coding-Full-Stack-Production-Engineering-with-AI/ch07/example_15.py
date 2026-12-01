def verify_ch07_gates() -> None:
    """Offline smoke test for SQL, heap, and retainer-delta helpers."""
    plan = [{"Plan": {"Node Type": "Seq Scan", "Relation Name": "orders", "Actual Rows": 2500}}]
    assert len(check_plan_budgets(plan)) == 1
    s0, s1, s2 = {"Closure": (10, 8000)}, {"Closure": (50, 24000)}, {"Closure": (90, 40000)}
    assert detect_monotonic_leaks(s0, s1, s2)[0][0] == "Closure"
    assert find_top_retainer_delta(s0, s2) == ("Closure", 400.0)
