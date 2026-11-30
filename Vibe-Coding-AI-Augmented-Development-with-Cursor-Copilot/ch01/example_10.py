# recipe_03_context_budget.py
def check_context_budget(buckets: dict[str, str], total_cap: int = 32000) -> dict[str, int | list[str]]:
    ratios = {"rules": 0.05, "spec": 0.10, "code": 0.50, "errors": 0.15, "history": 0.20}
    usage = {name: (len(text) + 3) // 4 for name, text in buckets.items()}
    over_budget = [
        f"{name}:{usage[name]}>{int(total_cap * ratios[name])}"
        for name in ratios
        if usage.get(name, 0) > int(total_cap * ratios[name])
    ]
    total_used = sum(usage.values())
    if total_used > total_cap:
        over_budget.append(f"total:{total_used}>{total_cap}")
    return {"total_tokens": total_used, "violations": over_budget}
