import ast
from copy import deepcopy
SWAP_OPS = {ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Lt: ast.LtE, ast.Eq: ast.NotEq}

class BoundaryMutator(ast.NodeTransformer):
    def __init__(self, target_index: int) -> None:
        self.target_index, self.seen = target_index, 0

    def visit_Compare(self, node: ast.Compare) -> ast.AST:
        for i, op in enumerate(node.ops):
            if type(op) in SWAP_OPS:
                if self.seen == self.target_index:
                    node.ops[i] = SWAP_OPS[type(op)]()
                self.seen += 1
        return self.generic_visit(node)
