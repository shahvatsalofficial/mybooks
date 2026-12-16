def safe_chunk_text(text: str, source: str, max_words: int = 40, overlap: int = 10) -> list[tuple[str, str, str]]:
    if overlap >= max_words:
        raise ValueError(f"overlap ({overlap}) must be smaller than max_words ({max_words})")
    return chunk_text(text, source, max_words=max_words, overlap=overlap)
