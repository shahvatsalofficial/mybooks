import os

def notify_slack(rollout_name: str, namespace: str, reason: str) -> None:
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook_url:
        return
    body = json.dumps({
        "text": f"Canary rollback executed for `{rollout_name}` in `{namespace}`: {reason}"
    }).encode("utf-8")
    req = urllib.request.Request(webhook_url, data=body, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=5).read()
