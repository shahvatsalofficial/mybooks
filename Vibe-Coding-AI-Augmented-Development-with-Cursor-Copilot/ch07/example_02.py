# vibeguard_debug/traceback_normalizer.py (Part 2: Trace Container)
@dataclass(frozen=True)
class NormalizedTrace:
    exc_type: str
    exc_message: str
    app_frames: tuple[FrameInfo, ...]
    dropped_frames: int

def is_app_frame(path: str, project_root: str) -> bool:
    norm = path.replace("\\", "/")
    root = project_root.replace("\\", "/").rstrip("/")
    if "site-packages" in norm or "/lib/python" in norm:
        return False
    return norm.startswith(root) or not norm.startswith("/")
