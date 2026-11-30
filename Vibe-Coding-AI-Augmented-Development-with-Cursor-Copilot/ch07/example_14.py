# recipe_7_1_fingerprint.py
import hashlib

def exception_fingerprint(
    exc_type: str, frames: list[tuple[str, int, str]]
) -> str:
    top_frames = frames[-3:]
    parts = [exc_type.strip()]
    for file_path, line_no, func_name in top_frames:
        parts.append(f"{file_path}:{line_no}:{func_name}")
    signature = "|".join(parts)
    return hashlib.sha256(signature.encode("utf-8")).hexdigest()[:16]

fp = exception_fingerprint("KeyError", [("worker.py", 42, "parse_event")])
print(f"Fingerprint: {fp}")
