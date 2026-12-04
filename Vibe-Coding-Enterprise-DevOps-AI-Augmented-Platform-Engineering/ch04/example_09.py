def guard_cardinality(
    metric_name: str,
    label_samples: dict[str, list[str]],
    max_series: int = 5000,
    buckets: int = 1,
) -> list[str]:
    errors = check_label_names(metric_name, list(label_samples.keys()))
    total = estimate_series_count(label_samples, buckets=buckets)
    if total > max_series:
        errors.append(f"Metric '{metric_name}' est. {total} series > {max_series}")
    return errors
