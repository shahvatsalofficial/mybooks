import json


def check_iam_wildcards(entry: dict) -> list[dict]:
    if entry.get("type") != "aws_iam_policy":
        return []
    raw_policy = (entry.get("change", {}).get("after") or {}).get("policy", "{}")
    statements = json.loads(raw_policy).get("Statement", [])
    bad = [s for s in statements if s.get("Action") == "*" and s.get("Resource") == "*"]
    if not bad:
        return []
    return [{"address": entry.get("address", "unknown"), "rule": "NO_ADMIN_WILDCARD"}]
