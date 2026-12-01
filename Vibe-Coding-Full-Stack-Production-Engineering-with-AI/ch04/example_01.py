import re

REQUIRED_KEYS = {"type", "title", "status", "detail"}
LEAK_RE = re.compile(r"(Traceback|at Object\.|SELECT\s+\*|psycopg|sqlx::)", re.I)

def validate_problem_details(payload: dict[str, object]) -> list[str]:
    """Validate an RFC 7807 error payload and check for internal leaks."""
    errors = [f"Missing RFC 7807 key: {k}" for k in sorted(REQUIRED_KEYS - payload.keys())]
    status = payload.get("status")
    if not isinstance(status, int) or not (400 <= status <= 599):
        errors.append(f"Invalid HTTP error status: {status!r}")
    detail = str(payload.get("detail", ""))
    if LEAK_RE.search(detail):
        errors.append("SECURITY: Internal stack or SQL detail leaked in response.")
    return errors
