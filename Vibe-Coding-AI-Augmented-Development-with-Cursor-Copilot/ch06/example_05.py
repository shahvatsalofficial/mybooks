from typing import Protocol

class TaskValidator(Protocol):
    def validate(self, title: str, cents: int) -> list[str]:
        raise NotImplementedError

class StrictValidator:
    def validate(self, title: str, cents: int) -> list[str]:
        return [] if title and cents >= 0 else ["invalid_task"]

def submit_task(validator: TaskValidator, title: str, cents: int) -> bool:
    return len(validator.validate(title, cents)) == 0

print(submit_task(StrictValidator(), "Audit", 500))
