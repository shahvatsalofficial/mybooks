def legacy_prorate(cents: int, days: int) -> int: return (cents * days + 15) // 30
def v2_prorate(cents: int, days: int) -> int: return round(cents * (days / 30))

def prorate_shim(cents: int, days: int) -> int:
    expected = legacy_prorate(cents, days)
    try:
        actual = v2_prorate(cents, days)
        if actual != expected:
            print(f"MISMATCH({cents},{days}): legacy={expected} v2={actual}")
    except Exception as exc:
        print(f"ERROR({cents},{days}): {exc}")
    return expected

print("result:", prorate_shim(1001, 15))
