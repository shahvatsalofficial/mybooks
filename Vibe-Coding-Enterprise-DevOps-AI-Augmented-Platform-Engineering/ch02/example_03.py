def check_container_resources(pod_name: str, container: dict) -> list[AdmissionViolation]:
    res = container.get("resources") or {}
    cname = container.get("name", "unknown")
    missing = []
    for section in ("requests", "limits"):
        for metric in ("cpu", "memory"):
            if not (res.get(section) or {}).get(metric):
                missing.append(f"{section}.{metric}")
    if not missing:
        return []
    return [AdmissionViolation(f"{pod_name}/{cname}", "RESOURCE_BOUNDS", f"Missing: {','.join(missing)}")]


def check_network_policy_coverage(resources: list[dict]) -> list[AdmissionViolation]:
    has_workloads = any(r.get("kind") in {"Deployment", "StatefulSet", "DaemonSet"} for r in resources)
    has_netpol = any(r.get("kind") == "NetworkPolicy" for r in resources)
    if has_workloads and not has_netpol:
        return [AdmissionViolation("namespace", "NETPOL_REQUIRED", "Workload namespace lacks a NetworkPolicy")]
    return []
