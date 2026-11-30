from dataclasses import dataclass

@dataclass(frozen=True)
class RequestProfile:
    max_latency_ms: int
    max_cost_per_mtok: float
    requires_deep_reasoning: bool

def route_model(req: RequestProfile) -> str:
    if req.max_latency_ms <= 600 and req.max_cost_per_mtok <= 1.50:
        return "claude-haiku"
    if req.requires_deep_reasoning and req.max_cost_per_mtok >= 15.0:
        return "claude-opus"
    return "claude-sonnet"
