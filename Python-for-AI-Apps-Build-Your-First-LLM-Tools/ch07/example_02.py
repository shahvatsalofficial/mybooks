from __future__ import annotations
import time
from dataclasses import dataclass
from pydantic import ValidationError
from eval_runner import GOLDEN_DATASET, EvalPrediction, GoldenCase, mock_supportpulse_pipeline

@dataclass(frozen=True)
class EvalSummary:
    total: int
    schema_pass_rate: float
    accuracy_rate: float
    policy_pass_rate: float
    avg_latency_ms: float

def run_golden_eval(cases: list[GoldenCase]) -> EvalSummary:
    schema_ok = 0
    accurate = 0
    policy_ok = 0
    latencies: list[float] = []

    for case in cases:
        t0 = time.perf_counter()
        raw = mock_supportpulse_pipeline(case.ticket_text)
        latencies.append((time.perf_counter() - t0) * 1000)

        try:
            pred = EvalPrediction.model_validate_json(raw)
            schema_ok += 1
        except ValidationError as exc:
            print(f"[FAIL-SCHEMA] {case.case_id}: {exc}")
            continue

        cat_match = pred.category == case.expected_category
        pri_match = pred.priority == case.expected_priority
        doc_match = case.required_doc is None or pred.cited_doc == case.required_doc
        if cat_match and pri_match and doc_match:
            accurate += 1
        else:
            print(f"[FAIL-ACC] {case.case_id}: got=({pred.category},{pred.priority},{pred.cited_doc})")

        if case.forbidden_phrase and case.forbidden_phrase in pred.reply.lower():
            print(f"[FAIL-POLICY] {case.case_id}: contained '{case.forbidden_phrase}'")
        else:
            policy_ok += 1

    n = len(cases)
    return EvalSummary(
        total=n,
        schema_pass_rate=round(schema_ok / n, 3),
        accuracy_rate=round(accurate / n, 3),
        policy_pass_rate=round(policy_ok / n, 3),
        avg_latency_ms=round(sum(latencies) / n, 3),
    )

if __name__ == "__main__":
    summary = run_golden_eval(GOLDEN_DATASET)
    print(f"Golden Eval Summary ({summary.total} cases):")
    print(f"  Schema Pass Rate : {summary.schema_pass_rate * 100:.1f}%")
    print(f"  Accuracy Rate    : {summary.accuracy_rate * 100:.1f}%")
    print(f"  Policy Pass Rate : {summary.policy_pass_rate * 100:.1f}%")
    print(f"  Avg Latency      : {summary.avg_latency_ms} ms")
    assert summary.schema_pass_rate == 1.0, "Schema gate failed!"
    assert summary.accuracy_rate >= 0.90, "Accuracy regression detected!"
    assert summary.policy_pass_rate == 1.0, "Policy violation detected!"
    print("CI REGRESSION GATE: PASSED")
