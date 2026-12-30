# Enterprise Publishing Analytics Showcase

An independent, synthetic demonstration of publication and citation analytics engineering. No production code, credentials, infrastructure identifiers or business records are included.

## Foundation

Synthetic source events → latest-record reconciliation → DuckDB dimensional models → Gold Parquet exports. Two simulated batches illustrate a revised citation count. SQLite persists raw events, accepted batches, latest publication records and quarantined rows. Batch commits are transactional, replay is idempotent, and changed batch content or missing batch sequences are rejected. Gold exports rebuild from committed state; this is a local synthetic demonstration, not a distributed production deployment.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python pipeline.py
dbt build --profiles-dir .
python report.py
```

Outputs: journal dimension, publication fact and journal-year mart. Tests check reconciliation, latest-record selection and repeatability. All counts are synthetic. GitHub Actions runs tests and exports artifacts.

## Architecture and governance

See [architecture](docs/architecture.md) and [data contract](docs/data-contract.md). dbt builds staging, dimensions, facts and journal-year marts with uniqueness, relationship and reconciliation tests. The standalone HTML report is generated at outputs/report.html and included with CI Parquet artifacts.

## Databricks citation lab

The [Databricks notebook](examples/databricks/Databricks_Citation_Analytics.ipynb) is a standalone exercise using embedded synthetic events. Import it into a Databricks workspace, select Serverless compute and run all cells in a sandbox schema where you can create tables.

The notebook uses PySpark and Spark SQL to validate source events, keep the latest valid record per publication and calculate citation KPIs by journal and publication year. It saves and verifies a managed Delta table. The expected fixture contains 11 publications, 8 known citation counts, 6 cited publications and 32 citations across 7 journal-year groups.

The fixture SQL and notebook syntax were checked locally. The project owner also ran the notebook successfully in Databricks Free Edition, including its data checks and Delta table verification. The repo includes the corrected Delta write mode (`error`), which fails rather than overwriting if the target table is created after the existence check.

## Boundaries

This is a local synthetic demonstration. Cloud deployment is a documented design, not a live deployment. The report is HTML, not Power BI. No production data or proprietary code is included.
