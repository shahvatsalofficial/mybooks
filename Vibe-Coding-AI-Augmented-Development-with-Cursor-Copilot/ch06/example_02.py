import ast
SOURCE = "# record_task('ignored')\ndef run():\n    record_task('API', 1500)\n    record_task(title='UI', cents=2200, legacy_flag=True)\n"
class CallAuditor(ast.NodeVisitor):
    def visit_Call(self, node: ast.Call) -> None:
        if isinstance(node.func, ast.Name) and node.func.id == "record_task":
            kws = [k.arg for k in node.keywords]
            print(f"line {node.lineno}: args={len(node.args)} kwargs={kws}")
        self.generic_visit(node)
CallAuditor().visit(ast.parse(SOURCE))
