def audit_tool_catalog(tools: list[dict]) -> dict[str, object]:
    names = [t.get("name", "") for t in tools]
    descs = [t.get("description", "").strip() for t in tools]
    empty = [n for n, d in zip(names, descs) if len(d) < 15]
    seen, dupes = set(), []
    for d in descs:
        if d in seen:
            dupes.append(d)
        seen.add(d)
    return {
        "count": len(tools),
        "exceeds_cliff": len(tools) > 20,
        "short_descriptions": empty,
        "duplicate_descriptions": dupes,
    }
