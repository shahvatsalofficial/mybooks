# truthiness_demo.py — Common truthiness behavior
empty_list = []
non_empty_str = "False"  # Careful: non-empty string is truthy!

print("bool([]):", bool(empty_list))
print("bool('False'):", bool(non_empty_str))
print("bool(0):", bool(0))
