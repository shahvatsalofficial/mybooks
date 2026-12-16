from __future__ import annotations
import math
import re
from dataclasses import dataclass

TOKEN_RE = re.compile(r"[a-z0-9_]+")

@dataclass(frozen=True)
class DocChunk:
    chunk_id: str
    source: str
    text: str
    vector: tuple[float, ...]

def chunk_text(text: str, source: str, max_words: int = 40, overlap: int = 10) -> list[tuple[str, str, str]]:
    words = text.split()
    if not words:
        return []
    step = max(1, max_words - overlap)
    chunks: list[tuple[str, str, str]] = []
    for idx, start in enumerate(range(0, len(words), step), start=1):
        window = words[start : start + max_words]
        chunks.append((f"{source}#c{idx}", source, " ".join(window)))
        if start + max_words >= len(words):
            break
    return chunks

def embed_text(text: str, dims: int = 64) -> tuple[float, ...]:
    vec = [0.0] * dims
    tokens = TOKEN_RE.findall(text.lower())
    for tok in tokens:
        bucket = sum(ord(ch) * (i + 1) for i, ch in enumerate(tok)) % dims
        vec[bucket] += 1.0
    norm = math.sqrt(sum(v * v for v in vec))
    if norm == 0.0:
        return tuple(vec)
    return tuple(round(v / norm, 6) for v in vec)

def cosine_similarity(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    return round(sum(x * y for x, y in zip(a, b)), 4)
