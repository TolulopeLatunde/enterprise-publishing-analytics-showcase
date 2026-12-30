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

## Boundaries

This is a local synthetic demonstration. Cloud deployment is a documented design, not a live deployment. The report is HTML, not Power BI. No production data or proprietary code is included.
