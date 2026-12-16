from __future__ import annotations
from rag_engine import DocChunk, chunk_text, cosine_similarity, embed_text

DOCS: dict[str, str] = {
    "billing_policy.md": (
        "Duplicate charges on Pro plans are refunded within 3 business days. "
        "Customers must provide the invoice ID starting with ORD- to verify the charge. "
        "Annual plan cancellations within 14 days qualify for a full refund."
    ),
    "sso_troubleshooting.md": (
        "Error SAML_ERR_403 occurs when the Identity Provider certificate has rotated "
        "without updating the SupportPulse metadata XML. Download the new IdP certificate "
        "and upload it under Settings > Security > SAML Configuration."
    ),
    "webhooks_guide.md": (
        "Every SupportPulse webhook request includes an X-Pulse-Signature HMAC-SHA256 header. "
        "Rotate your webhook secret in Settings > Developers and keep the old secret active for 24 hours."
    ),
}

def build_index(docs: dict[str, str]) -> list[DocChunk]:
    index: list[DocChunk] = []
    for source, body in docs.items():
        for chunk_id, src, text in chunk_text(body, source=source, max_words=28, overlap=6):
            index.append(DocChunk(chunk_id=chunk_id, source=src, text=text, vector=embed_text(text)))
    return index

def retrieve(index: list[DocChunk], query: str, top_k: int = 2, min_score: float = 0.25) -> list[tuple[float, DocChunk]]:
    q_vec = embed_text(query)
    scored = [(cosine_similarity(q_vec, ch.vector), ch) for ch in index]
    scored.sort(key=lambda item: item[0], reverse=True)
    return [(score, ch) for score, ch in scored[:top_k] if score >= min_score]

def answer_with_rag(index: list[DocChunk], question: str) -> str:
    hits = retrieve(index, question, top_k=2, min_score=0.25)
    if not hits:
        return "I could not find verified documentation to answer that question. Escalating to human support."
    context_lines = [f"[{ch.chunk_id} | score={score}] {ch.text}" for score, ch in hits]
    citations = ", ".join(ch.chunk_id for _, ch in hits)
    return (
        "Grounded Context:\n"
        + "\n".join(context_lines)
        + f"\nAnswer: Based on {citations}, follow the documented procedure above."
    )

if __name__ == "__main__":
    kb = build_index(DOCS)
    print(f"Indexed {len(kb)} chunks.")
    print("--- Query 1 ---")
    print(answer_with_rag(kb, "How do I fix SAML_ERR_403 after rotating our certificate?"))
    print("--- Query 2 ---")
    print(answer_with_rag(kb, "What is the recipe for chocolate cake?"))
