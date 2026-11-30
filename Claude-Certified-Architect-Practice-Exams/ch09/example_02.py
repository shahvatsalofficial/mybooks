def evaluate_readiness(results: list[DomainResult]) -> dict[str, object]:
    total_correct = sum(r.correct for r in results)
    total_items = sum(r.total for r in results)
    scaled_score = round((total_correct / total_items) * 1000)
    weak_domains = [r.domain_id for r in results if not r.passed()]
    ready = scaled_score >= 760 and not weak_domains
    return {
        "scaled_score": scaled_score,
        "weak_domains": weak_domains,
        "exam_ready": ready,
    }
