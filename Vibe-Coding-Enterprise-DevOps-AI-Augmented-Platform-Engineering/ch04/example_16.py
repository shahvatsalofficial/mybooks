def run_observability_audit(
    otel_cfg: dict, samples: dict, log_evt: dict
) -> dict[str, list[str]]:
    clean_log = scrub_record(log_evt)
    return {
        "otel": audit_otel_pipeline(otel_cfg),
        "cardinality": guard_cardinality("checkout_attempts_total", samples),
        "logs": validate_log_event(clean_log),
    }
