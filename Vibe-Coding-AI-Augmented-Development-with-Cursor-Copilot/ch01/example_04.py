# vibe_quickwin/cli.py
from spec_loader import FeatureSpec, validate_spec
from scaffold_gen import render_module, render_test
from diff_guard import scan_source

spec = FeatureSpec("idempotency", "normalize_key", (("raw_key", "str"),), "str")
assert not validate_spec(spec)
module_src = render_module(spec)
test_src = render_test(spec)
findings = scan_source(module_src)
print(f"Module lines: {len(module_src.splitlines())}")
print(f"Test lines: {len(test_src.splitlines())}")
print(f"Diff-Guard findings: {len(findings)}")
print("STATUS: PASS" if not findings else f"STATUS: FAIL {findings}")
