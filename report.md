# DAM405 Programming Assignment 1

## Reproducible, Tested Data Pipeline

**Submitted by:** Tshering Wangpo Dorji

## 1. Introduction

This assignment converts a raw retail transaction extract into a reliable, queryable dataset. Here it uses a CSV which has a transaction source and a JSON product catalogue. The pipeline is deliberately deterministic and offline-friendly: the raw inputs are version-controlled, transformation functions are modular, invalid data is rejected before storage, and the curated result is written to SQLite.

## 2. Architecture

```mermaid
flowchart LR
    A[transactions.csv] --> I[Ingestion]
    B[products.json] --> I
    I --> T[Typed cleaning and enrichment]
    T --> Q{Data-quality gate}
    Q -- rejected --> E[Pipeline stops with error]
    Q -- passed --> S[(SQLite curated_sales)]
    S --> V[SQL queries and reporting]
```

The executable path is 
```mermaid
flowchart LR
    read_transactions --> transform_transactions --> validate_curated_data --> write_sqlite
```

## 3. Data engineering lifecycle and undercurrents

| Lifecycle stage                | Implementation                                                                                                                                       |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ingestion                      | `ingestion.py` reads CSV with pandas and JSON with Python's standard library.                                                                        |
| Transformation                 | `transform.py` parses dates, converts numeric fields, standardises regions, joins product attributes, and derives `revenue` and `transaction_month`. |
| Storage/serving                | `storage.py` writes the curated table `curated_sales` to SQLite.                                                                                     |
| Quality                        | `quality.py` rejects missing columns, empty data, duplicate IDs, nulls, invalid quantity/price, and incorrect revenue.                               |
| Governance and reproducibility | Inputs, dependencies, tests, CI, and run instructions are version-controlled; paths are derived from the project location.                           |
| Security                       | No secrets or credentials are required.                                                                                                              |

## 4. Sources, formats and storage decision

The transaction source that I choosed is `data/raw/transactions.csv`; the product dimension is `data/raw/products.json`. 

By Using thses two formats demonstrates format-aware ingestion while keeping the assessment runnable without an external service. SQLite was selected because it is a zero-server, queryable relational store suitable for a small curated dataset and easy for another team member to inspect.

## 5. Data-quality gate

The gate runs after transformation and before SQLite writing. It rejects an empty frame, missing required columns, duplicate transaction IDs, null values, non-positive quantities, negative prices, and revenue that does not equal quantity multiplied by unit price. A raised `ValueError` prevents the storage stage from running.

## 6. Results and evidence

### Commands to run

Open a terminal in the repository root and copy and paste these commands. For a fresh clone, run the setup block first:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then run the pipeline and query its SQLite output:

```bash
python -m src.retail_pipeline.pipeline
```
```bash
sqlite3 data/curated/retail.db "SELECT transaction_id, product_name, revenue FROM curated_sales;"
```
![alt text](<Images/sqlite data which is curated.png>)

The expected result is 10 curated rows and total revenue of 359.50. Finally, run the automated checks:

```bash
pytest -q
ruff check .
```


If we are using the already-created local environment instead of creating a fresh one, use `.venv311/bin/python` in place of `python` for the three Python commands above.

### Evidence to insert in the report

![alt text](<Images/src retail pipeline.png>)
After running the pipeline and SQLite query, capture the terminal showing the command and its output. Insert the image directly below this line:

![alt text](<Images/pytest and ruff check.png>)
After running `pytest -q` and `ruff check .`, capture the terminal showing `3 passed` and `All checks passed!`. Insert the image directly below this line:

![alt text](Images/action.png)
Push the repository to GitHub, by opening the repository's **Actions** tab, select the latest `CI` workflow.

The local pipeline command creates `data/curated/retail.db`. The SQLite query used above is:

```bash
sqlite3 data/curated/retail.db "SELECT transaction_id, product_name, revenue FROM curated_sales;"
```

The ten-row result demonstrates that all raw transactions were retained, product attributes were joined, and the derived revenue/month fields were produced consistently.

## 7. Limitations and next steps

The sample data is synthetic and small, so it does not test network failures, schema drift at scale, partitioning, or late-arriving records. A production version would ingest a maintained public API or object-store landing zone, add structured logging and metrics, use a schema registry or Great Expectations, and schedule the pipeline with a workflow orchestrator. Additional tests would cover malformed dates, unknown product IDs, and database write failures.

## 8. Sources and integrity declaration

The implementation uses pandas, pytest, Ruff, Python's `json` and `sqlite3` modules, and GitHub Actions documentation. The student should add any dataset/library URLs required by the tutor and declare AI assistance according to institutional policy. This report and code must be reviewed and understood by the submitting student before submission.
