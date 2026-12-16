# string_methods.py — Cleaning messy user input
raw_tag = "  Python-Basics  "
cleaned = raw_tag.strip().lower().replace("-", "_")

print("Original:", repr(raw_tag))
print("Cleaned :", repr(cleaned))
print("Prefix  :", cleaned[:6])
