# proj09_log_extractor.py — Extract ERROR lines from application logs
def extract_errors(log_lines: list[str]) -> list[str]:
    """Return formatted line numbers and messages for ERROR entries."""
    matches = []
    for line_no, line in enumerate(log_lines, start=1):
        if "ERROR" in line:
            matches.append(f"L{line_no}: {line.strip()}")
    return matches


sample_logs = ["INFO Started", "ERROR Timeout on /api", "INFO Retry", "ERROR Disk full"]
for err in extract_errors(sample_logs):
    print(err)
