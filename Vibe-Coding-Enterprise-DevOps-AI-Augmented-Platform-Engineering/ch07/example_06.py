def detect_cycles(deps_map: dict[str, list[str]]) -> list[str]:
    state: dict[str, int] = {}
    cycled: list[str] = []
    def dfs(node: str) -> bool:
        state[node] = 1
        for dep in deps_map.get(node, []):
            if state.get(dep) == 1 or (state.get(dep, 0) == 0 and dfs(dep)):
                cycled.append(node)
                return True
        state[node] = 2
        return False
    for pkg in sorted(deps_map):
        if state.get(pkg, 0) == 0:
            dfs(pkg)
    return sorted(set(cycled))
