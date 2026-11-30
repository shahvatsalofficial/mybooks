import ast

RULES = {"contracts": {"services", "api"}, "models": {"api"}}
FILES = {"contracts": "from services import calc\n", "models": "import api.routes\n"}

for mod, src in FILES.items():
    banned = RULES.get(mod, set())
    for node in ast.walk(ast.parse(src)):
        target = None
        if isinstance(node, ast.ImportFrom) and node.module:
            target = node.module.split(".")[0]
        elif isinstance(node, ast.Import):
            target = node.names[0].name.split(".")[0]
        if target in banned:
            print(f"VIOLATION: {mod} -> {target} (line {node.lineno})")
