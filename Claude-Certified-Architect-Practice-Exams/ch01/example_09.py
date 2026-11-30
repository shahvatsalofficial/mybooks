# Stretch Solution
def simulate_cache_savings(requests: int, prefix_tokens: int) -> float:
    uncached_cost = requests * prefix_tokens * 3.0 / 1_000_000
    first_write = prefix_tokens * 3.75 / 1_000_000
    cache_reads = (requests - 1) * prefix_tokens * 0.30 / 1_000_000
    return round(uncached_cost - (first_write + cache_reads), 4)

print("Saved USD:", simulate_cache_savings(1000, 10_000))
