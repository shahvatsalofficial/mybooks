def hybrid_retrieve(index: list[DocChunk], query: str, top_k: int = 2) -> list[tuple[float, DocChunk]]:
    q_vec = embed_text(query)
    q_tokens = set(TOKEN_RE.findall(query.lower()))
    results: list[tuple[float, DocChunk]] = []
    for ch in index:
        vec_score = cosine_similarity(q_vec, ch.vector)
        ch_tokens = set(TOKEN_RE.findall(ch.text.lower()))
        kw_score = len(q_tokens & ch_tokens) / max(1, len(q_tokens))
        combined = round(0.7 * vec_score + 0.3 * kw_score, 4)
        results.append((combined, ch))
    results.sort(key=lambda item: item[0], reverse=True)
    return results[:top_k]
