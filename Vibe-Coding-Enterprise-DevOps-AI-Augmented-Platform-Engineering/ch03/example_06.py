def lint_oidc_isolation(workflow: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    top_perms = workflow.get("permissions")
    if isinstance(top_perms, dict) and top_perms.get("id-token") == "write":
        errors.append("Top-level 'id-token: write' is forbidden")
    for job_id, job in workflow.get("jobs", {}).items():
        perms = job.get("permissions") or {}
        if isinstance(perms, dict) and perms.get("id-token") == "write":
            if "environment" not in job:
                errors.append(f"Job '{job_id}' grants OIDC without environment")
    return errors
