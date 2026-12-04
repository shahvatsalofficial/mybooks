def run_security_bundle(policy_json: str, cves_json: str, py_source: str) -> dict[str, object]:
    iam_issues = audit_iam_policy(policy_json)
    cve_report = evaluate_cve_gate(cves_json)
    secret_issues = scan_python_secrets(py_source)
    passed = not iam_issues and not cve_report["blocked"] and not secret_issues
    return {
        "passed": passed,
        "iam_issues": iam_issues,
        "blocked_cves": cve_report["blocked"],
        "secret_issues": secret_issues,
    }
