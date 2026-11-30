import ast

def extract_imports(src: str) -> list[str]:
    mods: set[str] = set()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Import):
            mods.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            mods.add(node.module.split(".")[0])
    return sorted(mods)

sample = "import os.path, json\nfrom models.task import Task\n"
print(extract_imports(sample))
