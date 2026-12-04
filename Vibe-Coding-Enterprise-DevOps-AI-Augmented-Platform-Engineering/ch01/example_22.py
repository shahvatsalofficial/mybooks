import re

LAYER_ORDER = {"01-network": 1, "02-data": 2, "03-compute": 3}


def validate_layer_deps(layer_sources: dict[str, str]) -> list[str]:
    violations: list[str] = []
    pattern = re.compile(r'key\s*=\s*"(0[1-3]-[a-z]+)/')
    for current_layer, hcl_text in layer_sources.items():
        for ref_layer in pattern.findall(hcl_text):
            if LAYER_ORDER.get(ref_layer, 99) >= LAYER_ORDER.get(current_layer, 0):
                violations.append(f"Cycle/inversion: {current_layer} -> {ref_layer}")
    return violations
