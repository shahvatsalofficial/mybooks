import ast

src = "ts = utcnow()  # type: ignore[attr-defined]\n"
tree = ast.parse(src)
lines = src.splitlines(keepends=True)
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "utcnow":
        line = lines[node.lineno - 1]
        lines[node.lineno - 1] = line[:node.col_offset] + "now_utc()" + line[node.end_col_offset:]
print("".join(lines), end="")
