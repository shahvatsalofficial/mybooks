def diff_component_fields(base_comps: dict, cand_comps: dict) -> list[str]:
    breaks: list[str] = []
    for name, schema in base_comps.items():
        cand_schema = cand_comps.get(name, {})
        base_props = set(schema.get("properties", {}))
        cand_props = set(cand_schema.get("properties", {}))
        for missing in sorted(base_props - cand_props):
            breaks.append(f"BREAKING: {name} removed property '{missing}'")
        new_req = set(cand_schema.get("required", [])) - set(schema.get("required", []))
        for req in sorted(new_req):
            breaks.append(f"BREAKING: {name} added required field '{req}'")
    return breaks
