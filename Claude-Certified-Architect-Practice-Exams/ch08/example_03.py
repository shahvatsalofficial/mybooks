if __name__ == "__main__":
    results = {"D1": (19, 22), "D2": (13, 16), "D3": (14, 16), "D4": (12, 14), "D5": (9, 12)}
    misses = ["cache_prefix", "hook_exit_code", "cache_prefix", "mcp_scope", "thinking_turn"]
    for dom, (hits, total) in results.items():
        low, high = wilson_interval(hits, total)
        print(f"{dom}: {hits}/{total} | 95% CI [{low}%, {high}%] -> {readiness_flag(low)}")
    print("Top Miss Patterns:", summarize_misses(misses))
