# remediated_auth_check.py
def assert_admin_routes_protected(routes: list[tuple[str, bool]]) -> None:
    unprotected = [path for path, has_auth in routes if path.startswith("/admin") and not has_auth]
    if unprotected:
        raise AssertionError(f"Unprotected admin routes: {', '.join(unprotected)}")
