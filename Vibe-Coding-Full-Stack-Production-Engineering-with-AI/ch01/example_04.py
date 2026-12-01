import json, sys
from pathlib import Path
from validator_graph import find_cycles
from validator_contracts import audit_contracts

def main(fixture_path: str) -> int:
    data = json.loads(Path(fixture_path).read_text(encoding="utf-8"))
    errors = [f"CYCLE_ERR: {' -> '.join(c)}" for c in find_cycles(data.get("services", {}))]
    errors.extend(audit_contracts(data))
    for err in errors:
        print(err)
    print(f"SUMMARY: {len(errors)} violation(s) detected")
    return 1 if errors else 0
if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
