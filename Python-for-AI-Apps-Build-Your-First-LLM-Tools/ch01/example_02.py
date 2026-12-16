from __future__ import annotations
import os
import time
from dataclasses import dataclass, field
from typing import Protocol

PRICING_PER_1M_USD: dict[str, tuple[float, float]] = {
    "gpt-4o-mini": (0.15, 0.60),
    "claude-3-5-haiku-latest": (0.80, 4.00),
    "gemini-2.5-flash": (0.15, 0.60),
}

@dataclass(frozen=True)
class LLMRequest:
    system_prompt: str
    user_prompt: str
    model: str = "gpt-4o-mini"
    temperature: float = 0.2
    max_tokens: int = 512

@dataclass(frozen=True)
class LLMResponse:
    provider: str
    model: str
    content: str
    input_tokens: int
    output_tokens: int
    latency_ms: float
    estimated_cost_usd: float
    metadata: dict[str, str] = field(default_factory=dict)

class LLMProvider(Protocol):
    name: str
    def complete(self, req: LLMRequest) -> LLMResponse: ...

def estimate_cost(model: str, in_tok: int, out_tok: int) -> float:
    in_rate, out_rate = PRICING_PER_1M_USD.get(model, (0.50, 1.50))
    return round((in_tok * in_rate + out_tok * out_rate) / 1_000_000, 6)
