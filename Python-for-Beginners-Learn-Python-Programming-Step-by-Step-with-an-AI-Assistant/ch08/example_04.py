# proj04_word_counter.py — Count words, lines, and reading time
import math


def analyze_text(text: str, wpm: int = 200) -> dict:
    """Return line count, word count, and estimated reading minutes."""
    lines = text.splitlines()
    words = text.split()
    read_mins = max(1, math.ceil(len(words) / wpm)) if words else 0
    return {"lines": len(lines), "words": len(words), "minutes": read_mins}


sample_md = "# Chapter Notes\nPython makes text parsing fast.\nPractice daily."
stats = analyze_text(sample_md)
print(f"Lines: {stats['lines']} | Words: {stats['words']} | Read: ~{stats['minutes']} min")
