from __future__ import annotations
import re
from pydantic import BaseModel, ValidationError
from schemas import TicketTriage

FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", re.IGNORECASE | re.MULTILINE)

def strip_code_fences(raw: str) -> str:
    return FENCE_RE.sub("", raw.strip()).strip()

class MockStructuredBackend:
    """Simulates a noisy first response followed by a repaired second response."""
    def __init__(self) -> None:
        self.attempt = 0

    def generate(self, prompt: str) -> str:
        self.attempt += 1
        if self.attempt == 1:
            return (
                "```json\n"
                '{"category": "billing", "priority": "critical", '
                '"summary": "Duplicate charge on ORD-5510", '
                '"order_id": "ORD-5510", "requires_human": false, "confidence": 0.91}\n'
                "```"
            )
        return (
            '{"category": "billing", "priority": "critical", '
            '"summary": "Duplicate charge on ORD-5510", '
            '"order_id": "ORD-5510", "requires_human": true, "confidence": 0.91}'
        )

def extract_with_repair[T: BaseModel](
    backend: MockStructuredBackend,
    prompt: str,
    model_cls: type[T],
    max_repairs: int = 2,
) -> tuple[T, int]:
    current_prompt = prompt
    for attempt in range(1, max_repairs + 2):
        raw = backend.generate(current_prompt)
        cleaned = strip_code_fences(raw)
        try:
            return model_cls.model_validate_json(cleaned), attempt
        except ValidationError as exc:
            if attempt > max_repairs:
                raise
            current_prompt = (
                f"Your previous JSON failed validation:\n{exc}\n"
                f"Original request: {prompt}\nReturn ONLY valid JSON."
            )
    raise AssertionError("Unreachable")

if __name__ == "__main__":
    backend = MockStructuredBackend()
    triage, attempts = extract_with_repair(backend, "Classify: Charged twice on ORD-5510", TicketTriage)
    print(f"Parsed on attempt {attempts}: category={triage.category.value}, human={triage.requires_human}")
