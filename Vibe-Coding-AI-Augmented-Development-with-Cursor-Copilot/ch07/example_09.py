# vibeguard_debug/self_heal.py (Part 1: Result Model & AST Guard)
import ast
from dataclasses import dataclass
import hashlib
from typing import Callable

@dataclass(frozen=True)
class HealResult:
    succeeded: bool
    attempts: int
    final_source: str
    reason: str
