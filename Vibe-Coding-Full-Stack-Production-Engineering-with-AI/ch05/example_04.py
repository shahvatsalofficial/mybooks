import ast
from typing import Callable

def verify_mutation_kill_rate(source: str, test_fn: Callable[[dict], None]) -> float:
    tree = ast.parse(source)
    total = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Compare))
    killed = 0
    for idx in range(total):
        mutated = BoundaryMutator(idx).visit(deepcopy(tree))
        ast.fix_missing_locations(mutated)
        ns: dict = {}
        exec(compile(mutated, "<mutant>", "exec"), ns)
        try: test_fn(ns)
        except AssertionError: killed += 1
    return (killed / total) if total else 1.0
