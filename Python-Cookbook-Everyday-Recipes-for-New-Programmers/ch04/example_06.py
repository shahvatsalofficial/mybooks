import re

SECRET_QUERY_RE = re.compile(r"(api_key|token|secret)=([^&\s]+)", re.IGNORECASE)


def redact_url(url: str) -> str:
    return SECRET_QUERY_RE.sub(r"\1=[REDACTED]", url)


def redact_headers(headers: dict[str, str]) -> dict[str, str]:
    sensitive = {"authorization", "x-api-key", "cookie"}
    return {
        k: ("[REDACTED]" if k.lower() in sensitive else v)
        for k, v in headers.items()
    }


if __name__ == "__main__":
    print(redact_url("https://api.example.com/v1/prices?sku=KB&api_key=sk_live_9988"))
    print(redact_headers({"User-Agent": "PriceWatch/1.0", "Authorization": "Bearer abc123"}))
