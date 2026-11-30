from dataclasses import dataclass

PASS_SCORE = 720
WEIGHTS = {
    "D1_Models": 0.20, "D2_Prompting": 0.18, "D3_Agents": 0.22,
    "D4_ClaudeCode": 0.14, "D5_MCP": 0.14, "D6_Governance": 0.12,
}

@dataclass(frozen=True)
class DomainResult:
    domain: str
    correct: int
    total: int
