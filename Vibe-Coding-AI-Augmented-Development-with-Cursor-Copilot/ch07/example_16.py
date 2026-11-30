# recipe_7_3_self_heal_demo.py
from vibeguard_debug.self_heal import run_bounded_self_heal
BUGGY = "def avg(xs):\n    return sum(xs) / len(xs)\n"
def stub_proposer(_src: str, _err: str, attempt: int) -> str:
    if attempt == 1:
        return "def avg(xs):\n    try:\n        return sum(xs)/len(xs)\n    except Exception:\n        return None\n"
    return "def avg(xs):\n    return sum(xs) / len(xs) if xs else 0.0\n"
def verify(src: str) -> tuple[bool, str]:
    ns: dict[str, object] = {}
    exec(src, ns)
    assert ns["avg"]([2.0, 4.0]) == 3.0 and ns["avg"]([]) == 0.0
    return True, "OK"
res = run_bounded_self_heal(BUGGY, "ZeroDivisionError", stub_proposer, verify)
print(res.succeeded, res.attempts, res.reason)
