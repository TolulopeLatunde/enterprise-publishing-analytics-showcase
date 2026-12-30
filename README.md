# Enterprise Publishing Analytics Showcase

An independent, synthetic demonstration of publication and citation analytics engineering. No production code, credentials, infrastructure identifiers or business records are included.

## Foundation

Synthetic source events → latest-record reconciliation → DuckDB dimensional models → Gold Parquet exports. Two simulated batches illustrate a revised citation count. This foundation rebuilds from fixtures; it is not yet a persistent incremental ingestion system.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python pipeline.py
```

Outputs: journal dimension, publication fact and journal-year mart. Tests check reconciliation, latest-record selection and repeatability. All counts are synthetic. GitHub Actions runs tests and exports artifacts.

## Planned extensions

Persistent incremental checkpoints, dbt models and tests, explicit quarantine, cloud architecture and stakeholder reporting. No AWS deployment or live Power BI refresh is claimed.
