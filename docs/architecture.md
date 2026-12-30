# Architecture and deployment design

```mermaid
flowchart LR
 A[Synthetic batches] --> B[SQLite transaction and checkpoint]
 B --> C[DuckDB and Parquet]
 C --> D[dbt models and tests]
 D --> E[HTML stakeholder report]
```

Local execution is implemented. A proposed cloud adaptation would store immutable batch objects and versioned Parquet releases in S3, use conditional checkpoint writes, scoped GitHub OIDC roles, Glue external tables and Athena, and connect an authorised BI semantic model. This design is not deployed. A cloud implementation needs concurrency controls, schema evolution, recovery tests, monitoring, budget limits and separately verified BI refresh. No AWS identifiers or credentials are required here.
