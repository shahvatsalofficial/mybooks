import re
IMPORT_RE = re.compile(r"""from\s+['"]([^'"]+)['"]""")

def check_boundary_violations(
    source_layer: str, code: str, forbidden: dict[str, set[str]]
) -> list[str]:
    violations: list[str] = []
    blocked = forbidden.get(source_layer, set())
    for target in IMPORT_RE.findall(code):
        if "/internal/" in target or target.startswith("../../apps/"):
            violations.append(f"Deep internal import blocked: {target}")
        for layer in blocked:
            if f"@{layer}/" in target:
                violations.append(f"Layer {source_layer} cannot import {target}")
    return violations
