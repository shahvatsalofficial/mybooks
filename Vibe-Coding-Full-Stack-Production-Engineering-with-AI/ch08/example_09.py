def _check_deps_health(
    name: str, cfg: dict[str, Any], services: dict[str, Any]
) -> list[str]:
    """Validate that depends_on uses condition: service_healthy."""
    deps = cfg.get("depends_on", {})
    if isinstance(deps, list):
        return [f"{name}: list-style depends_on lacks service_healthy condition"]
    issues: list[str] = []
    for target, rule in deps.items():
        if not isinstance(rule, dict) or rule.get("condition") != "service_healthy":
            issues.append(f"{name}: dependency '{target}' must require service_healthy")
        if "healthcheck" not in services.get(target, {}):
            issues.append(f"{target}: missing healthcheck required by '{name}'")
    return issues
