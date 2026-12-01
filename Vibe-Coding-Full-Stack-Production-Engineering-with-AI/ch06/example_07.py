def find_removed_endpoints(base_spec: dict, head_spec: dict) -> list[str]:
    errors: list[str] = []
    base_paths = base_spec.get("paths", {})
    head_paths = head_spec.get("paths", {})
    for path, methods in base_paths.items():
        if path not in head_paths:
            errors.append(f"Removed endpoint path: {path}")
            continue
        for method in methods:
            if method not in head_paths[path]:
                errors.append(f"Removed method {method.upper()} on {path}")
    return errors
