import json

def build_oidc_trust_policy(account_id: str, org: str, repo: str, branch: str) -> str:
    provider = f"arn:aws:iam::{account_id}:oidc-provider/token.actions.githubusercontent.com"
    subject = f"repo:{org}/{repo}:ref:refs/heads/{branch}"
    cond = {
        "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
        "token.actions.githubusercontent.com:sub": subject,
    }
    stmt = {"Effect": "Allow", "Principal": {"Federated": provider}, "Action": "sts:AssumeRoleWithWebIdentity", "Condition": {"StringEquals": cond}}
    return json.dumps({"Version": "2012-10-17", "Statement": [stmt]}, indent=2)
