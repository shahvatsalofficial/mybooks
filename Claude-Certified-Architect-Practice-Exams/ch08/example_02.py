from collections import Counter


def summarize_misses(miss_tags: list[str]) -> list[tuple[str, int]]:
    counts = Counter(miss_tags)
    return counts.most_common()


def readiness_flag(ci_low: float, target: float = 72.0) -> str:
    if ci_low >= target:
        return "CERTIFIED_SAFE"
    if ci_low >= 60.0:
        return "BORDERLINE"
    return "REMEDIATE"
