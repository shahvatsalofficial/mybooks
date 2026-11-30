def run_agent_loop(client, messages: list[dict], max_turns: int = 6) -> str:
    for _ in range(max_turns):
        resp = client.create_message(messages)
        if resp["stop_reason"] == "end_turn":
            return resp["content"][0]["text"]
        if resp["stop_reason"] == "tool_use":
            calls = [b for b in resp["content"] if b["type"] == "tool_use"]
            results = [client.exec_tool(c["id"], c["name"], c["input"]) for c in calls]
            messages.append({"role": "assistant", "content": resp["content"]})
            messages.append({"role": "user", "content": results})
            continue
        raise RuntimeError(f"Halted on stop_reason={resp['stop_reason']}")
    raise RuntimeError("Exceeded max_turns budget")
