import ast

SOURCE = "record_task('A', 10)\nledger.record_task('B', 20)\n"

class CallAuditor(ast.NodeVisitor):
    def visit_Call(self, node: ast.Call) -> None:
        name = node.func.id if isinstance(node.func, ast.Name) else (
            node.func.attr if isinstance(node.func, ast.Attribute) else None
        )
        if name == "record_task":
            print(f"line {node.lineno}: matched {type(node.func).__name__}")
        self.generic_visit(node)

CallAuditor().visit(ast.parse(SOURCE))
