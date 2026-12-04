from collections import defaultdict, deque

def compute_affected(deps_map: dict[str, list[str]], changed: set[str]) -> list[str]:
    rev: dict[str, list[str]] = defaultdict(list)
    for pkg, deps in deps_map.items():
        for dep in deps:
            rev[dep].append(pkg)
    seen, queue = set(changed), deque(changed)
    while queue:
        curr = queue.popleft()
        for consumer in rev[curr]:
            if consumer not in seen:
                seen.add(consumer)
                queue.append(consumer)
    return sorted(seen)
