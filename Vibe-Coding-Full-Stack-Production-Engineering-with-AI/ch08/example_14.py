def verify_ch08_gates() -> None:
    """Offline smoke test for Dockerfile, Compose, and Canary gates."""
    bad_df = "FROM python:latest\nCOPY . .\nRUN pip install -r requirements.txt\n"
    assert len(lint_dockerfile(bad_df)) == 3
    assert len(check_layer_cache_order(bad_df)) == 1
    bad_compose = {"services": {"api": {"image": "api:latest", "depends_on": ["db"]}}}
    assert len(validate_compose_topology(bad_compose)) >= 3
    base = RevisionMetrics(requests=1000, errors_5xx=2, p99_ms=200.0)
    bad_canary = RevisionMetrics(requests=200, errors_5xx=10, p99_ms=450.0)
    assert evaluate_canary(base, bad_canary)[0] == "ROLLBACK"
