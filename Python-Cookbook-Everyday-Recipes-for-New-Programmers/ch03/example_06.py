DANGEROUS_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def sanitize_csv_cell(value: str) -> str:
    text = value.strip()
    if text.startswith(DANGEROUS_PREFIXES):
        return "'" + text
    return text


if __name__ == "__main__":
    samples = ["Mechanical Keyboard", "=HYPERLINK(\"http://bad.example\")", "+49.99"]
    for s in samples:
        print(f"{s!r} -> {sanitize_csv_cell(s)!r}")
