"""Read raw source files into data frames."""

import json
from pathlib import Path

import pandas as pd


def read_transactions(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def read_products(path: Path) -> pd.DataFrame:
    with path.open(encoding="utf-8") as file:
        return pd.DataFrame(json.load(file))