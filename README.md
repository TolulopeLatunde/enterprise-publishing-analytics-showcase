# Enterprise Publishing Analytics Showcase

An independent, synthetic demonstration of publication and citation analytics engineering. No production code, credentials, infrastructure identifiers or business records are included.

## Foundation

Synthetic source events → latest-record reconciliation → DuckDB dimensional models → Gold Parquet exports. Two simulated batches illustrate a revised citation count. SQLite persists raw events, accepted batches, latest publication records and quarantined rows. Batch commits are transactional, replay is idempotent, and changed batch content or missing batch sequences are rejected. Gold exports rebuild from committed state; this is a local synthetic demonstration, not a distributed production deployment.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python pipeline.py
```

Outputs: journal dimension, publication fact and journal-year mart. Tests check reconciliation, latest-record selection and repeatability. All counts are synthetic. GitHub Actions runs tests and exports artifacts.

## Planned extensions

dbt models and tests, expanded data contracts, cloud architecture and stakeholder reporting. No AWS deployment or live Power BI refresh is claimed.
