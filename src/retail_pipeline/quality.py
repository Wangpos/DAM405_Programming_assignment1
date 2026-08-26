"""Data-quality gate for curated records."""

import pandas as pd


def validate_curated_data(data: pd.DataFrame) -> None:
    required = {
        "transaction_id", "transaction_date", "product_id", "product_name",
        "category", "quantity", "unit_price", "revenue", "customer_region",
        "transaction_month",
    }
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if data.empty:
        raise ValueError("Quality gate rejected an empty dataset")
    if data["transaction_id"].duplicated().any():
        raise ValueError("Quality gate rejected duplicate transaction IDs")
    if data[list(required)].isna().any().any():
        raise ValueError("Quality gate rejected null values")
    if (data["quantity"] <= 0).any() or (data["unit_price"] < 0).any():
        raise ValueError("Quality gate rejected invalid quantity or price")
    expected_revenue = (data["quantity"] * data["unit_price"]).round(2)
    if (data["revenue"] != expected_revenue).any():
        raise ValueError("Quality gate rejected incorrect revenue values")