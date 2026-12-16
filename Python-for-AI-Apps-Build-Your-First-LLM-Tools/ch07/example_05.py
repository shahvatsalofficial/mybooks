from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class PerfMetrics:
    p95_latency_ms: float
    avg_cost_per_ticket_usd: float

def check_perf_budget(
    metrics: PerfMetrics,
    max_p95_ms: float = 2000.0,
    max_cost_usd: float = 0.002,
) -> list[str]:
    violations: list[str] = []
    if metrics.p95_latency_ms > max_p95_ms:
        violations.append(f"p95 latency {metrics.p95_latency_ms}ms > {max_p95_ms}ms")
    if metrics.avg_cost_per_ticket_usd > max_cost_usd:
        violations.append(f"cost USD {metrics.avg_cost_per_ticket_usd:.5f} > USD {max_cost_usd:.5f}")
    return violations

if __name__ == "__main__":
    ok = PerfMetrics(p95_latency_ms=850.0, avg_cost_per_ticket_usd=0.0004)
    too_slow = PerfMetrics(p95_latency_ms=2450.0, avg_cost_per_ticket_usd=0.0025)
    print("OK budget  :", check_perf_budget(ok))
    print("Over budget:", check_perf_budget(too_slow))
