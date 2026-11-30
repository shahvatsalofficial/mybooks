def find_cycles(graph: dict[str, list[str]]) -> list[list[str]]:
    state, cycles = {}, []
    def dfs(node: str, path: list[str]) -> None:
        state[node] = 1
        for nxt in graph.get(node, []):
            if state.get(nxt) == 1:
                cycles.append(path[path.index(nxt):] + [nxt])
            elif state.get(nxt, 0) == 0:
                dfs(nxt, path + [nxt])
        state[node] = 2
    for m in graph:
        if state.get(m, 0) == 0: dfs(m, [m])
    return cycles
deps = {"api": ["services"], "services": ["models", "validators"], "models": ["validators"], "validators": ["models"]}
print("cycles:", find_cycles(deps))
