from typing import Any


def validate_matrix_and_envs(workflow: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for job_id, job in workflow.get("jobs", {}).items():
        strategy = job.get("strategy") or {}
        if "matrix" in strategy and strategy.get("fail-fast") is False:
            errors.append(f"Job '{job_id}' disables fail-fast on matrix")
        if "prod" in job_id.lower() and "environment" not in job:
            errors.append(f"Job '{job_id}' targets prod without environment")
    return errors
