# proj03_converter.py — Dictionary-driven unit converter with Decimal
from decimal import Decimal

RATES_TO_USD = {
    "USD": Decimal("1.00"),
    "EUR": Decimal("1.08"),
    "INR": Decimal("0.012"),
}


def convert_to_usd(amount: str, currency: str) -> Decimal:
    """Convert an amount string from a supported currency to USD."""
    code = currency.strip().upper()
    if code not in RATES_TO_USD:
        raise ValueError(f"Unsupported currency: {code}")
    return (Decimal(amount) * RATES_TO_USD[code]).quantize(Decimal("0.01"))


print("50 EUR in USD:", convert_to_usd("50", "eur"))
print("1000 INR in USD:", convert_to_usd("1000", "INR"))
