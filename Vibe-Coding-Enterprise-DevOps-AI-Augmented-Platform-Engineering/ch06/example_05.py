def rank_hypotheses(logs_json: str) -> list[dict[str, object]]:
    lines = json.loads(logs_json)
    scored: list[dict[str, object]] = []
    for cause, patterns in FAILURE_SIGNATURES.items():
        hits = sum(1 for line in lines if any(p in line for p in patterns))
        if hits > 0:
            scored.append({"hypothesis": cause, "evidence_hits": hits})
    return sorted(scored, key=lambda x: int(x["evidence_hits"]), reverse=True)
