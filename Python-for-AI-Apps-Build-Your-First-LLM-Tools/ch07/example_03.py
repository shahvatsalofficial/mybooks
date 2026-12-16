from __future__ import annotations
from dataclasses import dataclass
from run_evals import EvalSummary

@dataclass(frozen=True)
class RegressionReport:
    passed: bool
    accuracy_delta: float
    schema_delta: float
    reason: str

def compare_against_baseline(
    baseline: EvalSummary,
    candidate: EvalSummary,
    max_accuracy_drop: float = 0.02,
) -> RegressionReport:
    acc_delta = round(candidate.accuracy_rate - baseline.accuracy_rate, 3)
    schema_delta = round(candidate.schema_pass_rate - baseline.schema_pass_rate, 3)

    if candidate.schema_pass_rate < 1.0:
        return RegressionReport(False, acc_delta, schema_delta, "Schema pass rate must be 100%")
    if candidate.policy_pass_rate < 1.0:
        return RegressionReport(False, acc_delta, schema_delta, "Policy pass rate must be 100%")
    if acc_delta < -max_accuracy_drop:
        return RegressionReport(
            False,
            acc_delta,
            schema_delta,
            f"Accuracy dropped by {abs(acc_delta) * 100:.1f}% (limit {max_accuracy_drop * 100:.1f}%)",
        )
    return RegressionReport(True, acc_delta, schema_delta, "Candidate meets or exceeds baseline")

if __name__ == "__main__":
    main_baseline = EvalSummary(total=50, schema_pass_rate=1.0, accuracy_rate=0.96, policy_pass_rate=1.0, avg_latency_ms=420.0)
    good_pr = EvalSummary(total=50, schema_pass_rate=1.0, accuracy_rate=0.98, policy_pass_rate=1.0, avg_latency_ms=410.0)
    bad_pr = EvalSummary(total=50, schema_pass_rate=1.0, accuracy_rate=0.90, policy_pass_rate=1.0, avg_latency_ms=450.0)

    print("Good PR:", compare_against_baseline(main_baseline, good_pr))
    print("Bad PR :", compare_against_baseline(main_baseline, bad_pr))
