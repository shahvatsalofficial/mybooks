# proj04_headings_build.py
def count_headings(text: str) -> int:
    """Count top-level Markdown heading lines starting with '# '."""
    return sum(1 for line in text.splitlines() if line.startswith("# "))


sample = "# Intro\nBody text\n# Setup\nMore text"
print("Headings found:", count_headings(sample))
