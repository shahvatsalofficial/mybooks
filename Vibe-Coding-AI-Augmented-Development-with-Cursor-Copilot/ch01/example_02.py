# vibe_quickwin/scaffold_gen.py
from spec_loader import FeatureSpec

def render_module(spec: FeatureSpec) -> str:
    params = ", ".join(f"{n}: {t}" for n, t in spec.inputs)
    return f'def {spec.function_name}({params}) -> {spec.return_type}:\n    return {spec.inputs[0][0]}\n'

def render_test(spec: FeatureSpec) -> str:
    args = ", ".join("1" if t == "int" else "'ok'" for _, t in spec.inputs)
    return (
        f"from {spec.module_name} import {spec.function_name}\n\n"
        f"def test_{spec.function_name}_smoke() -> None:\n"
        f"    assert {spec.function_name}({args}) is not None\n"
    )
