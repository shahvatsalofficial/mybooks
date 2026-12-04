def lint_github_workflow(workflow: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if "permissions" not in workflow:
        errors.append("Missing top-level 'permissions' block")
    for job_id, job in workflow.get("jobs", {}).items():
        env_keys = set((job.get("env") or {}).keys())
        leaked = sorted(env_keys & BANNED_ENV)
        if leaked:
            errors.append(f"Job '{job_id}' uses static secrets: {leaked}")
        for idx, step in enumerate(job.get("steps", [])):
            uses = step.get("uses")
            if uses and not is_pinned_action(str(uses)):
                errors.append(f"Job '{job_id}' step {idx} unpinned: {uses}")
    return errors
