def calculate_turn_cost(usage: dict[str, int], price_per_mtok: float = 3.0) -> dict[str, float]:
    uncached_in = usage.get("input_tokens", 0)
    cache_write = usage.get("cache_creation_input_tokens", 0)
    cache_read = usage.get("cache_read_input_tokens", 0)
    out_tokens = usage.get("output_tokens", 0)
    cost = (
        uncached_in * price_per_mtok + cache_write * price_per_mtok * 1.25
        + cache_read * price_per_mtok * 0.10 + out_tokens * price_per_mtok * 5.0
    ) / 1_000_000
    total_in = uncached_in + cache_write + cache_read
    hit_ratio = round(cache_read / total_in, 4) if total_in else 0.0
    return {"usd_cost": round(cost, 6), "cache_hit_ratio": hit_ratio}

sample = {"input_tokens": 200, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 18000, "output_tokens": 400}
print(calculate_turn_cost(sample))
