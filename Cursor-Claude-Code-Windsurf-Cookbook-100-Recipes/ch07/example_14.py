def format_leak_prompt(diff_payload: dict) -> str:
    suspects = [item for item in diff_payload["top_growth"] if item["size_diff_kb"] > 1024]
    if not suspects:
        return "No allocations exceeded 1024 KB threshold."
    lines = ["Diagnose the following Python memory growth suspects:"]
    for s in suspects:
        lines.append(f"- {s['location']} (+{s['size_diff_kb']} KB, +{s['count_diff']} blocks)")
    return "\n".join(lines)
