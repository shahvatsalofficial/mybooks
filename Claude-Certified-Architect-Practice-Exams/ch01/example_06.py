def allocate_context(
    window_limit: int, system_tokens: int, tool_tokens: int, max_output: int
) -> int:
    reserved = system_tokens + tool_tokens + max_output
    available = window_limit - reserved
    if available <= 0:
        raise ValueError(f"Context budget exhausted: reserved={reserved}")
    return available

print(allocate_context(200_000, 3_500, 8_200, 4_096))
