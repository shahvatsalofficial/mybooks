# vibeguard_gate/diff_gate.py (Part 1: Unified Diff Parser)
from dataclasses import dataclass

@dataclass(frozen=True)
class DiffStats:
    files_changed: int
    lines_added: int
    lines_removed: int

    @property
    def total_churn(self) -> int:
        return self.lines_added + self.lines_removed
