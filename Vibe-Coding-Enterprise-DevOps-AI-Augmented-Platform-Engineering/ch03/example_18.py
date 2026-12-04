from typing import Any


def check_cache_policy(pipeline: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for job_id, job in pipeline.items():
        if not isinstance(job, dict) or "script" not in job:
            continue
        cache = job.get("cache") or {}
        if isinstance(cache, dict) and cache.get("policy") == "pull-push":
            rules = str(job.get("rules") or "")
            if "CI_DEFAULT_BRANCH" not in rules:
                errors.append(f"Job '{job_id}' allows unprotected cache push")
    return errors
