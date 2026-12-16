def should_alert(
    sku: str,
    price: float,
    target: float,
    state: dict[str, float],
    min_drop: float = 1.0,
) -> bool:
    if price > target:
        return False
    previous = state.get(sku)
    if previous is None:
        return True
    return (previous - price) >= min_drop
