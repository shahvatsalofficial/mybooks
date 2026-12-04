def render_slo_alert_rule(service: str, slo_target: float) -> dict[str, str]:
    burn, ratio = compute_burn_rate_threshold(slo_target, 0.02, 1.0)
    expr = (
        f"slo:http_error_ratio:1h{{service='{service}'}} > {ratio} "
        f"and slo:http_error_ratio:5m{{service='{service}'}} > {ratio}"
    )
    return {
        "alert": f"{service}_HighErrorBudgetBurn",
        "expr": expr,
        "burn_rate": f"{burn}x",
        "severity": "page",
    }
