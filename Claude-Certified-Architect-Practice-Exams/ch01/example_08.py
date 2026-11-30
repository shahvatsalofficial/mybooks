# Check + Build Solution
def route_and_check(req: RequestProfile, ctx_tokens: int) -> str:
    available = allocate_context(200_000, 3_000, 5_000, 4_096)
    if ctx_tokens > available:
        raise ValueError("Payload exceeds safe context budget")
    return route_model(req)

print(route_and_check(RequestProfile(500, 1.0, False), 12_000))
