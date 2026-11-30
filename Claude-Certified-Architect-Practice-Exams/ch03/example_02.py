from concurrent.futures import ThreadPoolExecutor

def dispatch_parallel(calls: list[dict], registry: dict) -> list[dict]:
    def invoke(call: dict) -> dict:
        try:
            out = registry[call["name"]](**call["input"])
            return {"type": "tool_result", "tool_use_id": call["id"], "content": str(out)}
        except Exception as exc:
            msg = f"{type(exc).__name__}: {exc}"
            return {"type": "tool_result", "tool_use_id": call["id"], "is_error": True, "content": msg}
    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(invoke, calls))
