# exercise_build_contradictions.py
def detect_rule_contradictions(rules: dict[str, str]) -> list[str]:
    pairs = [("never use eval", "use eval"), ("always raise", "return none")]
    lowered = {name: body.lower() for name, body in rules.items()}
    conflicts: list[str] = []
    for pos, neg in pairs:
        pos_hits = [n for n, txt in lowered.items() if pos in txt]
        neg_hits = [n for n, txt in lowered.items() if neg in txt and pos not in txt]
        if pos_hits and neg_hits:
            conflicts.append(f"Conflict '{pos}' ({pos_hits}) vs '{neg}' ({neg_hits})")
    return conflicts

print(detect_rule_contradictions({"a.mdc": "Always raise on error.", "b.mdc": "Return None on miss."}))
