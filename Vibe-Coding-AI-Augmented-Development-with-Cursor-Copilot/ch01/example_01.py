# vibe_quickwin/spec_loader.py
from dataclasses import dataclass

@dataclass(frozen=True)
class FeatureSpec:
    module_name: str
    function_name: str
    inputs: tuple[tuple[str, str], ...]
    return_type: str

def validate_spec(spec: FeatureSpec) -> list[str]:
    errs = [f"Bad module: {spec.module_name}"] if not spec.module_name.isidentifier() else []
    if not spec.function_name.isidentifier():
        errs.append(f"Bad function: {spec.function_name}")
    return errs + (["Need >=1 input"] if not spec.inputs else [])
