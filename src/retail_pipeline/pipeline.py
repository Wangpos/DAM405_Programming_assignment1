"""Command-line entry point for the complete retail data pipeline."""

from pathlib import Path

from .ingestion import read_products, read_transactions
from .quality import validate_curated_data
from .storage import write_sqlite
from .transform import transform_transactions

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
OUTPUT = ROOT / "data" / "curated" / "retail.db"


def run_pipeline() -> None:
    raw_transactions = read_transactions(RAW / "transactions.csv")
    products = read_products(RAW / "products.json")
    curated = transform_transactions(raw_transactions, products)
    validate_curated_data(curated)
    write_sqlite(curated, OUTPUT)
    print(f"Pipeline succeeded: {len(curated)} rows written to {OUTPUT}")
    print(f"Total revenue: {curated['revenue'].sum():.2f}")


if __name__ == "__main__":
    run_pipeline()