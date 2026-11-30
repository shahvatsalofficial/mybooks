from dataclasses import dataclass
@dataclass(frozen=True)
class PromptSpec:
    context: str
    specification: str
    constraints: str
    verification: str

def compile_prompt(spec: PromptSpec) -> str:
    blocks: list[str] = []
    for name in ("context", "specification", "constraints", "verification"):
        val = getattr(spec, name).strip()
        if not val: raise ValueError(f"PromptSpec.{name} cannot be empty")
        blocks.append(f"<{name}>\n{val}\n</{name}>")
    return "\n\n".join(blocks)
