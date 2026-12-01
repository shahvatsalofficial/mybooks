import json
from validator_graph import find_cycles
from validator_contracts import audit_contracts

def run_full_gate(base: dict, cand: dict) -> dict:
    cycles = [" -> ".join(c) for c in find_cycles(cand.get("services", {}))]
    contracts = audit_contracts(cand)
    removed_paths = [
        p for p in base.get("paths", {}) if p not in cand.get("paths", {})
    ]
    total = len(cycles) + len(contracts) + len(removed_paths)
    return {"passed": total == 0, "cycles": cycles, "contracts": contracts, "removed_paths": removed_paths}
