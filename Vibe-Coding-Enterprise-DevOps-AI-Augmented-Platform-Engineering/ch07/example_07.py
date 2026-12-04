def audit_lockfile_alignment(manifests: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    registry: dict[str, tuple[str, str]] = {}
    issues: list[dict[str, str]] = []
    for pkg in sorted(manifests):
        for lib, ver in sorted(manifests[pkg].items()):
            norm = ver.lstrip("^~")
            if lib not in registry:
                registry[lib] = (pkg, norm)
            elif registry[lib][1] != norm:
                issues.append({
                    "library": lib, "package": pkg,
                    "found": norm, "expected": registry[lib][1],
                })
    return issues
