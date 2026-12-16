from __future__ import annotations
from dataclasses import dataclass
from rag_qa import DOCS, build_index, retrieve

@dataclass(frozen=True)
class RetrievalCase:
    query: str
    expected_source: str

def evaluate_retrieval(cases: list[RetrievalCase], top_k: int = 2) -> tuple[float, float]:
    kb = build_index(DOCS)
    hits = 0
    rr_sum = 0.0
    for case in cases:
        results = retrieve(kb, case.query, top_k=top_k, min_score=0.1)
        sources = [ch.source for _, ch in results]
        if case.expected_source in sources:
            hits += 1
            rank = sources.index(case.expected_source) + 1
            rr_sum += 1.0 / rank
    n = len(cases)
    return round(hits / n, 3), round(rr_sum / n, 3)

if __name__ == "__main__":
    cases = [
        RetrievalCase("How long do Pro duplicate charge refunds take?", "billing_policy.md"),
        RetrievalCase("SAML_ERR_403 after IdP certificate rotation", "sso_troubleshooting.md"),
        RetrievalCase("How do I rotate my webhook HMAC secret?", "webhooks_guide.md"),
    ]
    hit_rate, mrr = evaluate_retrieval(cases, top_k=2)
    print(f"Retrieval HitRate@2={hit_rate * 100:.1f}%, MRR@2={mrr}")
