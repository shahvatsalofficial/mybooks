def _check_cycles(indegree: dict[str, int], dependents: dict[str, list[str]]) -> list[str]:
    queue = deque([j for j, deg in indegree.items() if deg == 0])
    visited = 0
    while queue:
        curr = queue.popleft()
        visited += 1
        for nxt in dependents[curr]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if visited != len(indegree):
        return ["Cycle detected in GitLab CI 'needs' DAG"]
    return []
