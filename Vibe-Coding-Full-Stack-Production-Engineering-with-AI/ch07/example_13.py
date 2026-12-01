def check_buffer_hit_ratio(node: dict[str, Any], min_ratio: float = 0.90) -> str | None:
    """Flag plan nodes whose shared buffer hit ratio drops below threshold."""
    hits = node.get("Shared Hit Blocks", 0)
    reads = node.get("Shared Read Blocks", 0)
    total = hits + reads
    if total > 100 and (hits / total) < min_ratio:
        return f"Low buffer hit ratio {hits / total:.2f} in {node.get('Node Type')}"
    return None
