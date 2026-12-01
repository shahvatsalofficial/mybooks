def check_plan_budgets(
    plan_json: list[dict[str, Any]], max_seq_rows: int = 1000
) -> list[str]:
    """Return violations for large Seq Scans or high filter-discard ratios."""
    violations: list[str] = []
    root = plan_json[0]["Plan"]
    for node in walk_plan_nodes(root):
        rows = node.get("Actual Rows", 0)
        removed = node.get("Rows Removed by Filter", 0)
        if node.get("Node Type") == "Seq Scan" and rows > max_seq_rows:
            violations.append(f"Seq Scan on {node.get('Relation Name')}: {rows} rows")
        if removed > max_seq_rows * 5:
            violations.append(f"High filter discard ({removed} rows) in {node.get('Node Type')}")
    return violations
