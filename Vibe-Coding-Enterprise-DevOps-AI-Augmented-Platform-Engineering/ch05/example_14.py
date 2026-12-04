import json

def audit_iam_strict(policy_json: str) -> list[str]:
    findings = audit_iam_policy(policy_json)
    doc = json.loads(policy_json)
    for idx, stmt in enumerate(doc.get("Statement", [])):
        if "NotAction" in stmt or "NotResource" in stmt:
            findings.append(f"Stmt {idx}: NotAction/NotResource forbidden")
    return findings

test_doc = json.dumps({"Statement": [{"Effect": "Allow", "NotAction": ["iam:*"], "Resource": "arn:aws:s3:::b/*"}]})
print(audit_iam_strict(test_doc))
