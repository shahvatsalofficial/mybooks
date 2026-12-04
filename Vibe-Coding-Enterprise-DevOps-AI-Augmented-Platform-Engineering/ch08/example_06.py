SENSITIVE_KEYS = ("password", "secret", "token", "api_key")

def check_yaml_secret_keys(lines: list[str]) -> list[str]:
    masked: list[str] = []
    for line in lines:
        if ":" in line and not line.lstrip().startswith("#"):
            key, _, val = line.partition(":")
            if any(s in key.lower() for s in SENSITIVE_KEYS) and val.strip():
                masked.append(f"{key}: [REDACTED_VALUE]")
                continue
        masked.append(line)
    return masked
