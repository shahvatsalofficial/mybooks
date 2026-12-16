# custom_error.py — Defining and catching a domain-specific exception
class InvalidSessionError(Exception):
    """Raised when a study session fails business validation."""


def validate_minutes(minutes: int) -> int:
    if minutes <= 0:
        raise InvalidSessionError(f"Expected positive minutes, got {minutes}.")
    return minutes


try:
    validate_minutes(0)
except InvalidSessionError as err:
    print("Caught custom error:", err)
