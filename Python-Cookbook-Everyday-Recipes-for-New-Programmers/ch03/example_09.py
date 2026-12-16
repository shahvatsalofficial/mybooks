import pandas as pd


def latest_vendor_matrix(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    latest = df.sort_values("timestamp").drop_duplicates(subset=["sku", "vendor"], keep="last")
    return latest.pivot(index="sku", columns="vendor", values="price")
