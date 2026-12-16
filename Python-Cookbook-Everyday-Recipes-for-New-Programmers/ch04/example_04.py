class PriceWatchError(Exception):
    """Base exception for PriceWatch."""


class PriceFetchError(PriceWatchError):
    """Raised when a product price cannot be retrieved."""


def parse_price_payload(raw_text: str, sku: str) -> float:
    import json

    try:
        data = json.loads(raw_text)
        return float(data["price"])
    except (json.JSONDecodeError, KeyError, ValueError) as exc:
        raise PriceFetchError(f"Failed to parse price for {sku}") from exc


if __name__ == "__main__":
    try:
        parse_price_payload("{not-json}", "USB-HUB")
    except PriceFetchError as err:
        print(f"Caught: {err} | Cause: {type(err.__cause__).__name__}")
