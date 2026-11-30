# solution_stretch_ch08.py
from vibeguard_gate.lockfile_guard import find_hallucinated_imports

def verify_lockfile_sync(
    sources: list[str], lock_text: str
) -> dict[str, list[str]]:
    report: dict[str, list[str]] = {}
    for idx, src in enumerate(sources):
        bad = find_hallucinated_imports(src, lock_text)
        if bad:
            report[f"module_{idx}"] = bad
    return report
