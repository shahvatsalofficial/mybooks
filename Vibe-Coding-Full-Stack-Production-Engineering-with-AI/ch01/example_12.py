def diff_openapi_schemas(base: dict, cand: dict) -> list[str]:
    breaks: list[str] = []
    for path, methods in base.get("paths", {}).items():
        if path not in cand.get("paths", {}):
            breaks.append(f"BREAKING: removed path {path}")
            continue
        for method in methods:
            if method not in cand["paths"][path]:
                breaks.append(f"BREAKING: removed {method.upper()} {path}")
    return breaks
