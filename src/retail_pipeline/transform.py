"""Clean, type and enrich transaction data."""

import pandas as pd


def transform_transactions(
    transactions: pd.DataFrame, products: pd.DataFrame
) -> pd.DataFrame:
    result = transactions.copy()

    # Pass explicit format to bypass C-extension segfault in Python 3.14
    result["transaction_date"] = pd.to_datetime(
        result["transaction_date"], format="%Y-%m-%d", errors="coerce"
    )
    result["quantity"] = pd.to_numeric(result["quantity"], errors="coerce")
    result["unit_price"] = pd.to_numeric(result["unit_price"], errors="coerce")
    result["customer_region"] = result["customer_region"].str.strip().str.title()

    result = result.merge(
        products, on="product_id", how="left", validate="many_to_one"
    )

    result["revenue"] = (result["quantity"] * result["unit_price"]).round(2)
    result["transaction_month"] = (
        result["transaction_date"].dt.to_period("M").astype(str)
    )

    return result[
        [
            "transaction_id",
            "transaction_date",
            "product_id",
            "product_name",
            "category",
            "quantity",
            "unit_price",
            "revenue",
            "customer_region",
            "transaction_month",
        ]
    ]