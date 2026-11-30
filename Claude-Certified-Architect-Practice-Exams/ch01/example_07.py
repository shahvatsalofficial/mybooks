def validate_cache_prefix(blocks: list[dict[str, str]]) -> bool:
    for idx, block in enumerate(blocks):
        text = block.get("text", "")
        if "timestamp=" in text or "request_id=" in text:
            return False
        if block.get("cache_control") == "ephemeral":
            return idx == len(blocks) - 1 or len(text) >= 1024
    return False

sample = [{"text": "Static policy manual " * 120, "cache_control": "ephemeral"}]
print("Cache valid:", validate_cache_prefix(sample))
