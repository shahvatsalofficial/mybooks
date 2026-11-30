# vibeguard_debug/traceback_normalizer.py (Part 4: Frame Extractor)
def _extract_frames(lines: list[str], root: str) -> tuple[list[FrameInfo], int]:
    kept, dropped = [], 0
    for idx, line in enumerate(lines):
        match = FRAME_RE.match(line)
        if not match:
            continue
        path, line_no, func = match.groups()
        code = lines[idx + 1].strip() if idx + 1 < len(lines) else ""
        if is_app_frame(path, root):
            kept.append(FrameInfo(path, int(line_no), func.strip(), code))
        else:
            dropped += 1
    return kept, dropped
