import json

ESCALATION_ACTIONS = {"iam:PassRole", "iam:CreatePolicyVersion", "sts:AssumeRole"}

def _as_list(val: str | list[str] | None) -> list[str]:
    if val is None:
        return []
    return [val] if isinstance(val, str) else list(val)
