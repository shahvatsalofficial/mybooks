def score_exam(results: list[DomainResult]) -> dict[str, object]:
    weighted = sum((r.correct / r.total) * WEIGHTS[r.domain] for r in results)
    scaled = round(weighted * 1000)
    weak = [r.domain for r in results if (r.correct / r.total) < 0.72]
    return {"scaled_score": scaled, "passed": scaled >= PASS_SCORE, "weak": weak}

baseline = [
    DomainResult("D1_Models", 16, 20), DomainResult("D2_Prompting", 13, 20),
    DomainResult("D3_Agents", 15, 20), DomainResult("D4_ClaudeCode", 16, 20),
    DomainResult("D5_MCP", 12, 20), DomainResult("D6_Governance", 15, 20),
]
print(score_exam(baseline))
