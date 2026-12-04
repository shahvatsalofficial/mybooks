def find_version_drift(
    manifests: dict[str, dict[str, str]],
    allowlist: set[str] | None = None,
) -> dict[str, dict[str, str]]:
    seen: dict[str, dict[str, str]] = {}
    allowed = allowlist or set()
    for pkg, deps in manifests.items():
        for lib, ver in deps.items():
            if lib in allowed:
                continue
            seen.setdefault(lib, {})[pkg] = ver
    return {
        lib: pkgs for lib, pkgs in seen.items()
        if len(set(pkgs.values())) > 1
    }
