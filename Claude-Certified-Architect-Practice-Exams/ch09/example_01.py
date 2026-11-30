from dataclasses import dataclass

@dataclass(frozen=True)
class DomainResult:
    domain_id: int
    correct: int
    total: int
    min_ratio: float = 0.75

    def ratio(self) -> float:
        return self.correct / self.total if self.total > 0 else 0.0

    def passed(self) -> bool:
        return self.ratio() >= self.min_ratio
