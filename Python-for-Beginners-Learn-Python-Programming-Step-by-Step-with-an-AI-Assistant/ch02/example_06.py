# audit_traps.py — Spotting list aliasing and .sort() behavior
original_scores = [88, 95, 72]

# Buggy pattern: aliasing mutates the original list
alias_ref = original_scores
alias_ref.append(100)
print("Original mutated:", original_scores)

# Safe pattern: copy first, use sorted()
clean_copy = original_scores.copy()
ordered = sorted(clean_copy)
print("Ordered new list:", ordered)
