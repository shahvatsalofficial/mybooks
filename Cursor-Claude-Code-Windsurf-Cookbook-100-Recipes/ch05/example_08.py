from graphql import FieldNode, GraphQLError
from strawberry.extensions import SchemaExtension


def measure_depth(node, current_depth: int = 0) -> int:
    if not getattr(node, "selection_set", None):
        return current_depth
    return max(
        measure_depth(sel, current_depth + 1)
        for sel in node.selection_set.selections
        if isinstance(sel, FieldNode)
    )


class DepthLimitExtension(SchemaExtension):
    def __init__(self, max_depth: int = 5) -> None:
        self.max_depth = max_depth

    def on_validate(self) -> None:
        doc = self.execution_context.graphql_document
        if not doc:
            return
        for definition in doc.definitions:
            depth = measure_depth(definition)
            if depth > self.max_depth:
                self.execution_context.errors.append(
                    GraphQLError(f"Query depth {depth} exceeds maximum allowed depth of {self.max_depth}.")
                )
