def route_model(
    tier_policy: dict[str, object],
    endpoints: list[dict[str, object]],
) -> dict[str, object]:
    for ep in endpoints:
        if tier_policy["require_zdr"] and not ep.get("zdr_enabled"):
            continue
        if tier_policy["vpc_only"] and not ep.get("is_vpc"):
            continue
        if ep.get("region") in tier_policy["allowed_regions"]:
            return ep
    raise PermissionError("No compliant ZDR endpoint available for tier")
