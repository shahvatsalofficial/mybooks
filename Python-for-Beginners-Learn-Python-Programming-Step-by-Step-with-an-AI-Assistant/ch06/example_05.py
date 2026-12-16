# dotenv_lite.py — Zero-dependency .env parser for local dev
from pathlib import Path


def load_env_file(path: Path) -> dict[str, str]:
    """Parse KEY=VALUE lines from a .env file, ignoring comments."""
    if not path.exists():
        return {}
    env_map: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        clean = line.strip()
        if not clean or clean.startswith("#") or "=" not in clean:
            continue
        k, v = clean.split("=", 1)
        env_map[k.strip()] = v.strip().strip('"').strip("'")
    return env_map


print("Sample parsed keys:", list(load_env_file(Path(".env")).keys()))
