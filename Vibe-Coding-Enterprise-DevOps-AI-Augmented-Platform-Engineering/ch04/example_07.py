FORBIDDEN_LABELS = {
    "user_id", "account_id", "trace_id", "span_id",
    "request_id", "email", "ip", "raw_url", "timestamp",
}


def check_label_names(metric_name: str, labels: list[str]) -> list[str]:
    bad = sorted(set(labels) & FORBIDDEN_LABELS)
    if bad:
        return [f"Metric '{metric_name}' uses high-cardinality labels: {bad}"]
    if len(labels) > 6:
        return [f"Metric '{metric_name}' exceeds 6-label budget ({len(labels)})"]
    return []
