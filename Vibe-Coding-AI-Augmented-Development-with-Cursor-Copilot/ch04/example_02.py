import ast

def extract_interface_primer(source: str) -> str:
    tree = ast.parse(source)
    out: list[str] = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            sig = ast.unparse(node).splitlines()[0]
            doc = ast.get_docstring(node)
            out.append(f"{sig}\n    \"\"\"{doc}\"\"\"\n    ..." if doc else f"{sig}\n    ...")
        elif isinstance(node, ast.ClassDef):
            bases = ", ".join(ast.unparse(b) for b in node.bases)
            hdr = f"class {node.name}({bases}):" if bases else f"class {node.name}:"
            out.append(f"{hdr}\n    # {len(node.body)} members")
    return "\n\n".join(out)
