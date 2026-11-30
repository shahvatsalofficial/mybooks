sample_scores = [
    DomainResult(1, 17, 20, 0.80), DomainResult(2, 16, 20, 0.80),
    DomainResult(3, 16, 20, 0.80), DomainResult(4, 15, 20, 0.75),
    DomainResult(5, 16, 20, 0.75), DomainResult(6, 17, 20, 0.80),
]
report = evaluate_readiness(sample_scores)
assert report["scaled_score"] == 808
assert report["exam_ready"] is True
print(report)
