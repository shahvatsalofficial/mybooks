import ast
from copy import deepcopy

BIN_SWAPS = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.FloorDiv}

class ArithmeticMutator(ast.NodeTransformer):
    def __init__(self, target_index: int) -> None:
        self.target_index, self.seen = target_index, 0

    def visit_BinOp(self, node: ast.BinOp) -> ast.AST:
        if type(node.op) in BIN_SWAPS:
            if self.seen == self.target_index: node.op = BIN_SWAPS[type(node.op)]()
            self.seen += 1
        return self.generic_visit(node)
