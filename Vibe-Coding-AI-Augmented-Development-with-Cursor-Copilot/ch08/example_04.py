# vibeguard_gate/ast_security_scan.py (Part 1: Finding Model & Rules)
import ast
from dataclasses import dataclass

DANGEROUS_CALLS = {"eval", "exec"}
DANGEROUS_ATTRS = {("pickle", "loads"), ("pickle", "load"), ("marshal", "loads")}
SECRET_HINTS = ("api_key", "secret", "token", "password", "private_key")

@dataclass(frozen=True)
class SecurityFinding:
    rule_id: str
    line_no: int
    detail: str
