from dataclasses import dataclass


@dataclass(frozen=True)
class PacingSnapshot:
    elapsed_minutes: float
    answered_count: int
    total_questions: int = 80
    total_minutes: float = 160.0

    def status(self) -> str:
        expected = (self.elapsed_minutes / self.total_minutes) * self.total_questions
        delta = self.answered_count - expected
        pace = "AHEAD" if delta >= 0 else "BEHIND"
        return f"{pace} by {abs(delta):.1f} questions"
