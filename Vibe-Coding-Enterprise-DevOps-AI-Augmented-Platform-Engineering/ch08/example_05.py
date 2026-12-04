RESTRICTED_LICENSES = {"GPL-3.0", "AGPL-3.0", "SSPL-1.0"}

def evaluate_release_gate(
    deps: dict[str, str],
    exemptions: set[str],
    change_failure_rate: float,
) -> dict[str, object]:
    blocked = [
        f"{pkg}:{lic}" for pkg, lic in sorted(deps.items())
        if lic in RESTRICTED_LICENSES and pkg not in exemptions
    ]
    dora_healthy = change_failure_rate <= 0.15
    passed = len(blocked) == 0 and dora_healthy
    return {"passed": passed, "blocked_licenses": blocked, "dora_healthy": dora_healthy}
