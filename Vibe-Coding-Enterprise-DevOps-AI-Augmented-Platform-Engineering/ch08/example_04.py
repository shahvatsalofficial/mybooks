def scrub_prompt(text: str) -> tuple[str, int]:
    count = 0
    for pat in SECRET_PATTERNS:
        text, n = pat.subn("[REDACTED_SECRET]", text)
        count += n
    words = text.split(" ")
    for idx, word in enumerate(words):
        clean = word.strip(",;:\"'()[]{}")
        if len(clean) >= 24 and shannon_entropy(clean) >= 4.3:
            words[idx] = "[REDACTED_HIGH_ENTROPY]"
            count += 1
    return " ".join(words), count
