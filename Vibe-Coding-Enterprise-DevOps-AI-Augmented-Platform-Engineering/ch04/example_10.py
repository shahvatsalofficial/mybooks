def compute_burn_rate_threshold(
    slo_target: float,
    budget_fraction: float,
    window_hours: float,
    period_hours: float = 720.0,
) -> tuple[float, float]:
    error_budget = 1.0 - slo_target
    burn_rate = (budget_fraction * period_hours) / window_hours
    error_ratio = burn_rate * error_budget
    return round(burn_rate, 2), round(error_ratio, 6)
