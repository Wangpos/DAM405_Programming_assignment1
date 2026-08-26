# DAM405 Programming Assignment 1

Reproducible, tested data pipeline for analysing retail transactions. The pipeline reads a raw CSV transaction file and a JSON product catalogue, cleans and enriches the records, applies a data-quality gate, and writes a curated SQLite database.

## Project structure

```text
data/raw/             Input CSV and JSON sources
data/curated/         Generated SQLite database
src/retail_pipeline/  Ingestion, transformation, validation and storage modules
tests/                Automated transformation and quality-gate tests
report.md             Assignment report draft and evidence checklist
.github/workflows/    GitHub Actions CI
```

## Setup

Python 3.11+ is recommended.

```bash
python -m venv .venv
source .venv/bin/activate       # macOS/Linux
pip install -r requirements.txt
```

## Run the pipeline

From the repository root, run:

```bash
python -m src.retail_pipeline.pipeline
```

The command creates `data/curated/retail.db` and prints row counts and summary results. The SQLite table can be queried with:

```bash
sqlite3 data/curated/retail.db "SELECT * FROM curated_sales;"
```

## Test and lint

```bash
pytest -q
ruff check .
```

## Reproducibility and integrity

All input data used for the demonstration is included in `data/raw`; no secrets or absolute paths are required. The dataset is synthetic but representative of a retail transaction extract, allowing the pipeline and tests to run offline and deterministically. The report records design decisions, results, limitations, sources, and the evidence still required from the GitHub repository.

AI tools were used as an implementation aid. The student should review, understand, test, and declare this use in accordance with institutional policy.
