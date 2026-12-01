def audit_error_envelopes(spec: dict) -> list[str]:
    errors: list[str] = []
    for path, ops in spec.get("paths", {}).items():
        for method, meta in ops.items():
            for code, resp in meta.get("responses", {}).items():
                if str(code).startswith(("4", "5")):
                    media = resp.get("content", {})
                    if "application/problem+json" not in media:
                        errors.append(
                            f"RFC9457_ERR: {method.upper()} {path} {code} missing problem+json"
                        )
    return errors
