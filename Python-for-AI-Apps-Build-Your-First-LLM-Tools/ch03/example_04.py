from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class SamplingProfile:
    temperature: float
    top_p: float
    max_tokens: int

STEP_PROFILES: dict[str, SamplingProfile] = {
    "triage": SamplingProfile(temperature=0.0, top_p=1.0, max_tokens=150),
    "draft_reply": SamplingProfile(temperature=0.35, top_p=0.9, max_tokens=300),
}

def select_profile(step_name: str) -> SamplingProfile:
    if step_name not in STEP_PROFILES:
        raise KeyError(f"Unknown pipeline step: {step_name}")
    return STEP_PROFILES[step_name]

if __name__ == "__main__":
    for step in ("triage", "draft_reply"):
        prof = select_profile(step)
        print(f"{step}: temp={prof.temperature}, top_p={prof.top_p}, max_tokens={prof.max_tokens}")
