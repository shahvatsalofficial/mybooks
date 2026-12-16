def evaluate_bank(answers: list[tuple[int, bool]]) -> dict[str, float]:
    ai900 = [ok for qid, ok in answers if 1 <= qid <= 60]
    gcp = [ok for qid, ok in answers if 61 <= qid <= 120]
    return {
        "AI-900_pct": round((sum(ai900) / len(ai900)) * 100, 1) if ai900 else 0.0,
        "GCP_ACE_pct": round((sum(gcp) / len(gcp)) * 100, 1) if gcp else 0.0,
    }

sample = [(i, i % 5 != 0) for i in range(1, 121)]
print(evaluate_bank(sample))
