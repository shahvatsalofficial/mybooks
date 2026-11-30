def prune_messages(messages: list[dict], keep_recent: int = 6) -> list[dict]:
    if len(messages) <= keep_recent + 1:
        return list(messages)
    pinned = messages[0]
    dropped = len(messages) - 1 - keep_recent
    marker = {
        "role": "user",
        "content": f"[System Note: {dropped} earlier turns summarized/pruned.]",
    }
    return [pinned, marker] + messages[-keep_recent:]
