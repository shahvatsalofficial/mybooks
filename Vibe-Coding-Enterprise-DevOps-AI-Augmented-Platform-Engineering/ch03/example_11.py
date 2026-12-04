def validate_gitlab_dag(pipeline: dict[str, Any]) -> list[str]:
    jobs = extract_jobs(pipeline)
    errors: list[str] = []
    indegree = {j: 0 for j in jobs}
    dependents: dict[str, list[str]] = {j: [] for j in jobs}
    for job, deps in jobs.items():
        for dep in deps:
            if dep not in jobs:
                errors.append(f"Job '{job}' needs unknown job '{dep}'")
            else:
                indegree[job] += 1
                dependents[dep].append(job)
    return errors + _check_cycles(indegree, dependents)
