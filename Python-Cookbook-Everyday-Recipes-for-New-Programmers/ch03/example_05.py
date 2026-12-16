from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP


def apply_tax_and_parse_ts(price_str: str, tax_rate: str, iso_ts: str) -> dict[str, str]:
    subtotal = Decimal(price_str)
    rate = Decimal(tax_rate)
    total = (subtotal * (Decimal("1") + rate)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    dt = datetime.fromisoformat(iso_ts)
    return {
        "total": str(total),
        "date": dt.date().isoformat(),
    }


if __name__ == "__main__":
    print(apply_tax_and_parse_ts("84.50", "0.0825", "2027-01-15T14:30:00Z"))
