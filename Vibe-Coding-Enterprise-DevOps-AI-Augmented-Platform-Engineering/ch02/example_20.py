def check_host_isolation(pod_name: str, pod_spec: dict) -> list[str]:
    errors: list[str] = []
    if pod_spec.get("hostNetwork") is True:
        errors.append(f"{pod_name}: hostNetwork=true is forbidden")
    if pod_spec.get("hostPID") is True:
        errors.append(f"{pod_name}: hostPID=true is forbidden")
    for vol in pod_spec.get("volumes", []):
        if "hostPath" in vol:
            errors.append(f"{pod_name}: hostPath volume '{vol.get('name')}' is forbidden")
    return errors
