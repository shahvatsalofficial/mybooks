# proj08_flashcards.py — Automated quiz scorer
def grade_quiz(cards: list[tuple[str, str]], responses: list[str]) -> str:
    """Grade user responses against (question, answer) pairs."""
    score = 0
    for (question, expected), given in zip(cards, responses):
        if given.strip().lower() == expected.strip().lower():
            score += 1
    pct = (score / len(cards)) * 100 if cards else 0.0
    return f"Score: {score}/{len(cards)} ({pct:.0f}%)"


deck = [("Keyword to define a function?", "def"), ("Immutable sequence?", "tuple")]
print(grade_quiz(deck, ["DEF", "list"]))
