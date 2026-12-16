from __future__ import annotations
import json
from pathlib import Path
from prompt_registry import PromptTemplate

DEFAULT_CATALOG = [
    {
        "name": "ticket_triage",
        "version": "1.1.0",
        "system": "You are SupportPulse Triage. Classify the ticket inside <ticket> tags.",
        "user_template": "Policy: {policy_note}\n<ticket>\n{ticket_text}\n</ticket>",
        "required_vars": ["policy_note", "ticket_text"],
    }
]

def load_templates_from_json(raw_json: str) -> dict[str, PromptTemplate]:
    items = json.loads(raw_json)
    registry: dict[str, PromptTemplate] = {}
    for entry in items:
        tpl = PromptTemplate(
            name=entry["name"],
            version=entry["version"],
            system=entry["system"],
            user_template=entry["user_template"],
            required_vars=tuple(entry["required_vars"]),
        )
        # Smoke-test rendering at load time to catch unescaped braces early
        dummy_args = {var: f"sample_{var}" for var in tpl.required_vars}
        tpl.render(**dummy_args)
        registry[f"{tpl.name}:{tpl.version}"] = tpl
    return registry

if __name__ == "__main__":
    reg = load_templates_from_json(json.dumps(DEFAULT_CATALOG))
    for key, tpl in reg.items():
        print(f"Loaded {key} -> fingerprint={tpl.fingerprint}")
