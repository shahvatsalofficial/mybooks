def find_breaking_changes(base_spec: dict, head_spec: dict) -> list[str]:
    errors: list[str] = []
    base_schemas = base_spec.get("components", {}).get("schemas", {})
    head_schemas = head_spec.get("components", {}).get("schemas", {})
    for name, b_def in base_schemas.items():
        if name not in head_schemas:
            errors.append(f"Removed schema component: {name}")
            continue
        h_def = head_schemas[name]
        b_props = b_def.get("properties", {})
        h_props = h_def.get("properties", {})
        for prop in b_props:
            if prop not in h_props:
                errors.append(f"Removed property {name}.{prop}")
    return errors
