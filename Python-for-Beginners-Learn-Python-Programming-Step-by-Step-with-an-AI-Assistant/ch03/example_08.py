# fix_mutating_loop.py — Never remove from a list while iterating over it
durations = [10, 15, 45, 12, 60]

# Safe Pythonic fix: build a new list with a comprehension or loop
valid_durations = [d for d in durations if d >= 20]
print("Original:", durations)
print("Filtered:", valid_durations)
