import json

def parse_headless_output(raw_stdout: str) -> dict:
    payload = json.loads(raw_stdout)
    if payload.get("is_error", False):
        raise RuntimeError(f"Claude CI run failed: {payload.get('result', '')}")
    return {
        "result": payload.get("result", ""),
        "cost_usd": payload.get("total_cost_usd", 0.0),
        "session_id": payload.get("session_id", ""),
    }
