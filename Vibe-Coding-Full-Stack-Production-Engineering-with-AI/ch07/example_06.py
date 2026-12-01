from collections import defaultdict
from typing import Any

def summarize_heap_snapshot(data: dict[str, Any]) -> dict[str, tuple[int, int]]:
    """Aggregate (count, total_bytes) per constructor from a V8 heapsnapshot."""
    fields = data["snapshot"]["meta"]["node_fields"]
    stride = len(fields)
    name_idx, size_idx = fields.index("name"), fields.index("self_size")
    nodes, strings = data["nodes"], data["strings"]
    stats: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for offset in range(0, len(nodes), stride):
        cname = strings[nodes[offset + name_idx]]
        stats[cname][0] += 1
        stats[cname][1] += nodes[offset + size_idx]
    return {k: (v[0], v[1]) for k, v in stats.items()}
