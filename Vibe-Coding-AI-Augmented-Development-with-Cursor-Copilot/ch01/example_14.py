# recipe_05_rule_budget.py
def estimate_rule_tokens(mdc_text: str, cap: int = 250) -> dict[str, int | bool]:
    body = mdc_text.split("---", 2)[-1].strip()
    tokens = (len(body) + 3) // 4
    return {"chars": len(body), "tokens": tokens, "within_cap": tokens <= cap}

sample_mdc = (
    "---\ndescription: Core Python 3.12 safety\nalwaysApply: true\n---\n"
    "- Target Python 3.12 with explicit type annotations.\n"
    "- Never use eval, exec, or bare except clauses.\n"
    "- Raise explicit *Error subclasses; never fail open."
)
print("Rule budget:", estimate_rule_tokens(sample_mdc))
