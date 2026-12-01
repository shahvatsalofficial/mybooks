from dataclasses import dataclass


@dataclass(frozen=True)
class RevisionMetrics:
    requests: int
    errors_5xx: int
    p99_ms: float
