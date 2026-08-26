import pandas as pd
import pytest

from src.retail_pipeline.quality import validate_curated_data
from src.retail_pipeline.transform import transform_transactions


def source_frames() -> tuple[pd.DataFrame, pd.DataFrame]:
    transactions = pd.DataFrame(
        {
            "transaction_id": ["T001"],
            "transaction_date": ["2025-01-03"],
            "product_id": ["P100"],
            "quantity": [2],
            "unit_price": [12.5],
            "customer_region": [" north "],
        }
    )
    products = pd.DataFrame(
        {"product_id": ["P100"], "product_name": ["Notebook"], "category": ["Stationery"]}
    )
    return transactions, products


def test_transformation_types_cleans_and_enriches_data() -> None:
    transactions, products = source_frames()
    result = transform_transactions(transactions, products)

    assert result.loc[0, "transaction_date"] == pd.Timestamp("2025-01-03")
    assert result.loc[0, "customer_region"] == "North"
    assert result.loc[0, "revenue"] == 25.0
    assert result.loc[0, "transaction_month"] == "2025-01"
    assert result.loc[0, "category"] == "Stationery"


def test_quality_gate_rejects_duplicate_transaction_ids() -> None:
    transactions, products = source_frames()
    curated = transform_transactions(pd.concat([transactions, transactions]), products)

    with pytest.raises(ValueError, match="duplicate"):
        validate_curated_data(curated)


def test_quality_gate_rejects_non_positive_quantity() -> None:
    transactions, products = source_frames()
    transactions.loc[0, "quantity"] = 0
    curated = transform_transactions(transactions, products)

    with pytest.raises(ValueError, match="quantity"):
        validate_curated_data(curated)