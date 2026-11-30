# vibeguard_debug/traceback_normalizer.py (Part 3: Parser)
def normalize_traceback(
    raw_tb: str, project_root: str, max_frames: int = 5
) -> NormalizedTrace:
    lines = [ln.rstrip() for ln in raw_tb.strip().splitlines() if ln.strip()]
    frames, dropped = _extract_frames(lines, project_root)
    exc_line = lines[-1] if lines else "UnknownError: empty traceback"
    exc_type, _, exc_msg = exc_line.partition(":")
    kept = tuple(frames[-max_frames:])
    return NormalizedTrace(exc_type.strip(), exc_msg.strip(), kept, dropped)
