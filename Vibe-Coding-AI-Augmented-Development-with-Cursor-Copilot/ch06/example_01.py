import hashlib, json

def legacy_prorate(cents: int, days: int, active: bool = True) -> dict:
    if not active or days <= 0:
        return {"billed": 0, "status": "skipped"}
    return {"billed": (cents * days + 15) // 30, "status": "ok"}

def snapshot_digest(fn, cases: list[tuple]) -> str:
    results = [fn(*args) for args in cases]
    blob = json.dumps(results, sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:16]

MATRIX = [(10000, 15, True), (10000, 0, True), (999, 10, False), (3333, 7, True)]
baseline = snapshot_digest(legacy_prorate, MATRIX)
print("baseline_digest:", baseline)
