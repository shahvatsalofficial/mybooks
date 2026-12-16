# proj01_password_gen.py — Secure password generator using secrets
import secrets
import string


def generate_password(length: int = 12) -> str:
    """Generate a random password with letters, digits, and symbols."""
    if length < 8:
        raise ValueError("Password length must be at least 8.")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))


print("Generated 14-char password:", generate_password(14))
