import json

BLAME_TERMS = ("human error", "careless", "forgot to", "negligent")

def synthesize_postmortem(incident_json: str) -> str:
    data = json.loads(incident_json)
    summary = data["summary"]
    if any(term in summary.lower() for term in BLAME_TERMS):
        raise ValueError("Summary contains blame language; reframe around system gaps")
    lines = [f"# Post-Mortem: {data['incident_id']} — {data['title']}", "", f"**Summary:** {summary}", "", "## Timeline"]
    lines.extend(f"- `{ev['ts']}`: {ev['event']}" for ev in data["timeline"])
    lines.extend(["", "## Action Items"])
    lines.extend(f"- [{it['owner']}] {it['task']} (Due: {it['due']})" for it in data["actions"])
    return "\n".join(lines)
