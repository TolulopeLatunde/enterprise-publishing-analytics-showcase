# Architecture and deployment design

```mermaid
flowchart LR
 A[Synthetic batches] --> B[SQLite transaction and checkpoint]
 B --> C[DuckDB and Parquet]
 C --> D[dbt models and tests]
 D --> E[HTML stakeholder report]
```

The diagram shows the pipeline that runs locally. For a future AWS deployment, store immutable batches and versioned Parquet releases in S3 and use conditional writes for the checkpoint. Use scoped GitHub OIDC roles, register the tables in Glue and query them in Athena before connecting an authorised BI model. Deployment still needs concurrency controls, schema evolution, recovery tests, monitoring, budget limits and a separate BI refresh check.
