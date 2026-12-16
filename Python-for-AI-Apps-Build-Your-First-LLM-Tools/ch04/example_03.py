from __future__ import annotations
import hashlib
from dataclasses import dataclass
from rag_engine import chunk_text, cosine_similarity, embed_text

@dataclass(frozen=True)
class MetadataChunk:
    chunk_id: str
    source: str
    plan_tier: str  # "all" | "pro" | "enterprise"
    doc_hash: str
    text: str
    vector: tuple[float, ...]

class VectorStore:
    def __init__(self) -> None:
        self._chunks: list[MetadataChunk] = []
        self._source_hashes: dict[str, str] = {}

    def upsert_document(self, source: str, body: str, plan_tier: str = "all") -> str:
        doc_hash = hashlib.sha256(body.encode("utf-8")).hexdigest()[:12]
        if self._source_hashes.get(source) == doc_hash:
            return "unchanged"
        # Delete stale chunks for this source before inserting updated ones
        self._chunks = [c for c in self._chunks if c.source != source]
        for chunk_id, src, text in chunk_text(body, source=source, max_words=28, overlap=6):
            self._chunks.append(MetadataChunk(
                chunk_id=chunk_id,
                source=src,
                plan_tier=plan_tier,
                doc_hash=doc_hash,
                text=text,
                vector=embed_text(text),
            ))
        self._source_hashes[source] = doc_hash
        return "updated"

    def search(self, query: str, allowed_tiers: set[str], top_k: int = 2) -> list[tuple[float, MetadataChunk]]:
        q_vec = embed_text(query)
        candidates = [c for c in self._chunks if c.plan_tier in allowed_tiers]
        scored = [(cosine_similarity(q_vec, c.vector), c) for c in candidates]
        scored.sort(key=lambda item: item[0], reverse=True)
        return scored[:top_k]

if __name__ == "__main__":
    store = VectorStore()
    print("1st ingest:", store.upsert_document("sso.md", "SAML SSO requires Enterprise plan IdP XML.", plan_tier="enterprise"))
    print("2nd ingest:", store.upsert_document("sso.md", "SAML SSO requires Enterprise plan IdP XML.", plan_tier="enterprise"))
    print("Starter search hits:", len(store.search("SAML SSO", allowed_tiers={"all", "starter"})))
    print("Enterprise search hits:", len(store.search("SAML SSO", allowed_tiers={"all", "enterprise"})))
