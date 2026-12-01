from typing import Callable
TYPE_MAP = {"str": str, "int": int, "bool": bool, "float": float}

def verify_pact_interactions(
    contract: dict, provider_fn: Callable[[str, str, dict], tuple[int, dict]]
) -> list[str]:
    failures: list[str] = []
    for item in contract.get("interactions", []):
        req, exp = item["request"], item["response"]
        status, body = provider_fn(req["method"], req["path"], req.get("body", {}))
        if status != exp["status"]: failures.append(f"{item['description']}: {status} != {exp['status']}")
        for key, tname in exp.get("body_types", {}).items():
            if key not in body or not isinstance(body[key], TYPE_MAP[tname]):
                failures.append(f"{item['description']}: invalid '{key}'")
    return failures
