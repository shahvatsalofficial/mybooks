# Requires: pip install "psycopg[binary]" and a running PostgreSQL instance
# Shown with a clean repository wrapper you can swap between SQLite and Postgres
from typing import Protocol


class PriceRepo(Protocol):
    def record_price(self, sku: str, price: float, recorded_at: str) -> None: ...
    def latest_price(self, sku: str) -> float | None: ...


class PostgresPriceRepo:
    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    def record_price(self, sku: str, price: float, recorded_at: str) -> None:
        import psycopg

        with psycopg.connect(self.dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO price_history (sku, price, recorded_at) VALUES (%s, %s, %s)",
                    (sku, price, recorded_at),
                )

    def latest_price(self, sku: str) -> float | None:
        import psycopg
        from psycopg.rows import dict_row

        with psycopg.connect(self.dsn, row_factory=dict_row) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT price FROM price_history WHERE sku = %s ORDER BY recorded_at DESC LIMIT 1",
                    (sku,),
                )
                row = cur.fetchone()
                return float(row["price"]) if row else None


if __name__ == "__main__":
    repo = PostgresPriceRepo("postgresql://app:secret@localhost:5432/pricewatch")
    print("Postgres repo configured for:", repo.dsn.split("@")[-1])
