def audit_iam_policy(policy_json: str) -> list[str]:
    doc = json.loads(policy_json)
    findings: list[str] = []
    for idx, stmt in enumerate(doc.get("Statement", [])):
        if stmt.get("Effect") == "Allow":
            findings.extend(_audit_statement(idx, stmt))
    return findings
