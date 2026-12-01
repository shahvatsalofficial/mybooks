from typing import Any


def walk_plan_nodes(node: dict[str, Any]) -> list[dict[str, Any]]:
    """Flatten a PostgreSQL JSON EXPLAIN plan tree into a node list."""
    nodes = [node]
    for child in node.get("Plans", []):
        nodes.extend(walk_plan_nodes(child))
    return nodes
