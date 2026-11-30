TYPE_MAP = {"string": "string", "integer": "number", "boolean": "boolean"}

def to_ts_interface(name: str, schema: dict) -> str:
    req = set(schema.get("required", []))
    lines = [f"export interface {name} {{"]
    for field, spec in schema["properties"].items():
        if "enum" in spec:
            ts_type = " | ".join(f'"{v}"' for v in spec["enum"])
        else:
            ts_type = TYPE_MAP.get(spec["type"], "unknown")
        opt = "" if field in req else "?"
        lines.append(f"  readonly {field}{opt}: {ts_type};")
    lines.append("}")
    return "\n".join(lines)
