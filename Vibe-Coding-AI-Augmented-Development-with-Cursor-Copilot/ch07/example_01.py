# vibeguard_debug/traceback_normalizer.py (Part 1: Data Models)
from dataclasses import dataclass
import re

FRAME_RE = re.compile(r'^\s*File "([^"]+)", line (\d+), in (.+)$')

@dataclass(frozen=True)
class FrameInfo:
    file_path: str
    line_no: int
    func_name: str
    code_line: str
