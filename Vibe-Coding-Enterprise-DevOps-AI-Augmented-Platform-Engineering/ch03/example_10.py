from collections import deque
from typing import Any

RESERVED_KEYS = {"stages", "default", "variables", "workflow", "include"}

def extract_jobs(pipeline: dict[str, Any]) -> dict[str, list[str]]:
    jobs: dict[str, list[str]] = {}
    for key, val in pipeline.items():
        if key.startswith(".") or key in RESERVED_KEYS:
            continue
        if isinstance(val, dict) and "script" in val:
            raw_needs = val.get("needs") or []
            deps = [n["job"] if isinstance(n, dict) else str(n) for n in raw_needs]
            jobs[key] = deps
    return jobs
