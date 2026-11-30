import re

TAGS = ("context", "specification", "constraints", "verification")

def parse_compiled_spec(xml_text: str) -> PromptSpec:
    found: dict[str, str] = {}
    last_pos = -1
    for tag in TAGS:
        match = re.search(rf"<{tag}>\s*(.*?)\s*</{tag}>", xml_text, re.DOTALL)
        if not match or not match.group(1).strip() or match.start() <= last_pos:
            raise ValueError(f"Missing, empty, or out-of-order <{tag}>")
        last_pos = match.start()
        found[tag] = match.group(1).strip()
    return PromptSpec(**found)
