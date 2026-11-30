# verified_deps.py
class AuthTokenError(RuntimeError):
    pass

def require_bearer_user(header: str, verifier) -> str:
    if not header.startswith("Bearer "):
        raise AuthTokenError("Missing bearer prefix")
    token = header.removeprefix("Bearer ").strip()
    try:
        return verifier(token)
    except (TimeoutError, ValueError) as exc:
        raise AuthTokenError("Token verification failed") from exc

print("Verified user:", require_bearer_user("Bearer tok_ok", lambda t: "usr_42"))
