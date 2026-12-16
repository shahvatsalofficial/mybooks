# test_evals.py
from eval_runner import GOLDEN_DATASET
from run_evals import run_golden_eval

def test_golden_regression_gate() -> None:
    summary = run_golden_eval(GOLDEN_DATASET)
    assert summary.schema_pass_rate == 1.0
    assert summary.accuracy_rate >= 0.90
    assert summary.policy_pass_rate == 1.0
