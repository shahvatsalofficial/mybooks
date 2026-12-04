import re
from typing import Any

INJECT_RE = re.compile(r"\$\{\{\s*(github\.event\.|inputs\.)[^}]+\}\}")


def lint_shell_injection(workflow: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for job_id, job in workflow.get("jobs", {}).items():
        for idx, step in enumerate(job.get("steps", [])):
            script = str(step.get("run") or "")
            if INJECT_RE.search(script):
                errors.append(f"Job '{job_id}' step {idx} interpolates untrusted expr")
    return errors
