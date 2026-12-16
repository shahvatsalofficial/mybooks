import pandas as pd


def summarize_vendor_prices(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    df["sku"] = df["sku"].astype("string").str.strip().str.upper()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    summary = (
        df.groupby("sku", as_index=False)
        .agg(
            min_price=("price", "min"),
            avg_price=("price", "mean"),
            vendors=("vendor", "count"),
        )
        .sort_values("min_price")
    )
    summary["avg_price"] = summary["avg_price"].round(2)
    return summary


if __name__ == "__main__":
    raw_rows = [
        {"sku": "MECH-KB", "vendor": "Alpha", "price": "84.50"},
        {"sku": "MECH-KB", "vendor": "Beta", "price": "91.00"},
        {"sku": "USB-HUB", "vendor": "Alpha", "price": "29.99"},
        {"sku": "USB-HUB", "vendor": "Beta", "price": "bad"},
    ]
    print(summarize_vendor_prices(raw_rows).to_string(index=False))
