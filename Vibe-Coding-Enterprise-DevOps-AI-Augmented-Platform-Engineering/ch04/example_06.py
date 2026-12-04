def audit_otel_pipeline(config: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    pipelines = config.get("service", {}).get("pipelines", {})
    for name, pipe in pipelines.items():
        procs = pipe.get("processors") or []
        if not procs or procs[0] != "memory_limiter":
            errors.append(f"Pipeline '{name}' must start with memory_limiter")
        if not any("pii" in str(p) or "scrub" in str(p) for p in procs):
            errors.append(f"Pipeline '{name}' lacks a PII scrub processor")
    return errors
