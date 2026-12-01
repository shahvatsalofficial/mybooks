def find_cycles(services: dict[str, dict]) -> list[list[str]]:
    state: dict[str, int] = {name: 0 for name in services}
    cycles: list[list[str]] = []
    def dfs(node: str, trail: list[str]) -> None:
        state[node] = 1
        for dep in services[node].get("depends_on", []):
            if state.get(dep) == 1:
                cycles.append(trail[trail.index(dep):] + [dep])
            elif state.get(dep) == 0:
                dfs(dep, trail + [dep])
        state[node] = 2
    for svc in services:
        if state[svc] == 0:
            dfs(svc, [svc])
    return cycles
