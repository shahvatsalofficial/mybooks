def evaluate_bundle(bundle_path: Path) -> int:
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    resources = bundle.get("resources", [])
    violations: list[AdmissionViolation] = check_network_policy_coverage(resources)
    for item in resources:
        if item.get("kind") not in {"Deployment", "StatefulSet"}:
            continue
        name = item.get("metadata", {}).get("name", "unknown")
        pod_spec = item.get("spec", {}).get("template", {}).get("spec", {})
        if (pod_spec.get("securityContext") or {}).get("runAsNonRoot") is not True:
            violations.append(AdmissionViolation(name, "NON_ROOT_POD", "Pod runAsNonRoot must be true"))
        for container in pod_spec.get("containers", []):
            violations.extend(check_container_security(name, container))
            violations.extend(check_container_resources(name, container))
    for v in violations:
        print(f"[DENY] {v.rule} :: {v.resource} -> {v.message}")
    print(f"ADMISSION_SUMMARY: resources={len(resources)} violations={len(violations)}")
    return 1 if violations else 0
