# ai_diff_deps.py (Fast-Apply merge defect)
class AuthTokenError(RuntimeError):
    pass

def require_bearer_user(header: str, verifier) -> str | None:
    if not header.startswith("Bearer "):
        raise AuthTokenError("Missing bearer prefix")
    try:
        return verifier(header.removeprefix("Bearer ").strip())
    except TimeoutError:
        return None
