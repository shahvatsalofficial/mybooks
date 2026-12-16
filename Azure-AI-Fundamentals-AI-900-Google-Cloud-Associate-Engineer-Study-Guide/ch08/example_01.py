def score_domain_readiness(results: dict[str, tuple[int, int]]) -> None:
    total_ok = sum(ok for ok, _ in results.values())
    total_q = sum(tot for _, tot in results.values())
    pct = (total_ok / total_q) * 100
    print(f"Overall Mock Score: {total_ok}/{total_q} ({pct:.1f}%)")
    for domain, (ok, tot) in results.items():
        d_pct = (ok / tot) * 100
        flag = "PASS" if d_pct >= 75.0 else "REVIEW_REQUIRED"
        print(f"  {domain:28s} {ok:2d}/{tot:2d} ({d_pct:5.1f}%) [{flag}]")

score_domain_readiness({
    "Responsible AI & Workloads": (10, 12),
    "Azure ML Principles": (9, 12),
    "Computer Vision & NLP": (15, 20),
    "Generative AI (OpenAI)": (11, 16),
})
