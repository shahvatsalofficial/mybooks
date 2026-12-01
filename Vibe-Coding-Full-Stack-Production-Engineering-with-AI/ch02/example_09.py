def optimize_index_columns(
    equality_cols: list[tuple[str, int]],
    sort_cols: list[str],
    range_cols: list[str],
) -> list[str]:
    ordered_eq = [col for col, _ in sorted(equality_cols, key=lambda x: -x[1])]
    seen = set(ordered_eq)
    ordered_sort = [c for c in sort_cols if c not in seen and not seen.add(c)]
    ordered_range = [c for c in range_cols if c not in seen and not seen.add(c)]
    return ordered_eq + ordered_sort + ordered_range

print(optimize_index_columns([("status", 4), ("tenant_id", 50000)], ["created_at"], ["created_at"]))
