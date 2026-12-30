# Enterprise Publishing Analytics Showcase

I built this showcase to explain how I handle revisions in publishing data. It uses synthetic journal records to demonstrate the workflow from ingestion to reporting.

## Foundation

Two input batches show what happens when a citation count changes. SQLite keeps the raw events, accepted batches, current records and quarantined rows. Each batch commits as a unit. Replaying an accepted batch leaves the result unchanged, and altered or out-of-sequence batches are rejected. DuckDB and dbt use the committed records to build the reporting tables and Parquet exports.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python pipeline.py
dbt build --profiles-dir .
python report.py
```

Outputs: journal dimension, publication fact and journal-year mart. Tests check reconciliation, latest-record selection and repeatability. All counts are synthetic. GitHub Actions runs tests and exports artifacts.

## How the data is modelled

See [architecture](docs/architecture.md) and [data contract](docs/data-contract.md). dbt builds staging, dimensions, facts and journal-year marts with uniqueness, relationship and reconciliation tests. The pipeline writes the HTML report to `outputs/report.html`. GitHub Actions collects that report and the Parquet exports.

## Databricks citation lab

The [Databricks notebook](examples/databricks/Databricks_Citation_Analytics.ipynb) is a standalone exercise using embedded synthetic events. Import it into a Databricks workspace, select Serverless compute and run all cells in a sandbox schema where you can create tables.

I ran the notebook in Databricks Free Edition. It uses PySpark and Spark SQL to keep the latest valid record for each publication, calculate citation metrics by journal and year, and verify the managed Delta table. The checks expect 11 publications, 8 known citation counts, 6 cited publications and 32 citations across 7 journal-year groups.

## Where it runs

The main pipeline runs locally or in GitHub Actions and produces an HTML report. The Databricks lab runs separately. The architecture notes describe how the pipeline could run on AWS. All examples use synthetic data.
