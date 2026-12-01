from typing import Any


def validate_compose_topology(compose: dict[str, Any]) -> list[str]:
    """Verify Compose services have pinned tags, memory limits, and healthy deps."""
    services = compose.get("services", {})
    errors: list[str] = []
    for name, cfg in services.items():
        if str(cfg.get("image", "")).endswith(":latest"):
            errors.append(f"{name}: unpinned ':latest' image forbidden")
        limits = cfg.get("deploy", {}).get("resources", {}).get("limits", {})
        if "memory" not in limits and "mem_limit" not in cfg:
            errors.append(f"{name}: missing memory limit")
        errors.extend(_check_deps_health(name, cfg, services))
    return errors
