"""Persist curated data in SQLite."""

import sqlite3
from pathlib import Path

import pandas as pd


def write_sqlite(data: pd.DataFrame, database_path: Path) -> None:
    database_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(database_path) as connection:
        data.to_sql("curated_sales", connection, if_exists="replace", index=False)