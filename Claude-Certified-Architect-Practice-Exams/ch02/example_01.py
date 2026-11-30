import json
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class PromptAudit:
    has_xml_boundary: bool
    has_schema_contract: bool
    passed: bool

def audit_prompt(template: str, required_keys: set[str], sample_json: str) -> PromptAudit:
    has_xml = bool(re.search(r"<user_input>.*?</user_input>", template, re.S))
    parsed = json.loads(sample_json)
    has_keys = required_keys.issubset(parsed.keys())
    return PromptAudit(has_xml, has_keys, has_xml and has_keys)
