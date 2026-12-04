from collections import defaultdict


def detect_accidental_renames(resource_changes: list[dict]) -> list[str]:
    deletes: dict[str, list[str]] = defaultdict(list)
    creates: dict[str, list[str]] = defaultdict(list)
    for item in resource_changes:
        rtype = item.get("type", "")
        actions = item.get("change", {}).get("actions", [])
        if actions == ["delete"]:
            deletes[rtype].append(item.get("address", ""))
        elif actions == ["create"]:
            creates[rtype].append(item.get("address", ""))
    return [f"Potential rename on {t}: {deletes[t]} -> {creates[t]}" for t in deletes if t in creates]
