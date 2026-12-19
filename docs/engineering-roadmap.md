# Engineering roadmap

[Profile](../README.md) · [System design](architecture.md)

## In progress — repository analytics

Local collection and rendering are complete. After publication, verify the first scheduled run against the public repository list. Confirm that a same-day rerun with unchanged data creates no new commit.

## Planned — transaction lakehouse

| Stage | Build | Acceptance test |
| --- | --- | --- |
| Batch ingestion | Generate synthetic CSV files and land them in bronze with Azure Data Factory | Replaying a file leaves silver totals unchanged |
| CDC and modeling | Apply PySpark merges to Delta Lake and build a customer dimension | A late update splits the correct SCD Type 2 interval without overlaps |
| Streaming | Run Kafka locally with Docker and consume with Spark Structured Streaming | Restart from a checkpoint and compare daily totals with batch |
| Orchestration | Schedule reconciliation with Airflow and test gold models with dbt | A duplicate key fails the quality gate and blocks publication |
| Observability | Track freshness, lag and quarantine counts by run | Inject a delayed file and trace the alert back to its source |
| Governance | Mask identifiers and document lineage | A reporting role cannot read raw identifiers |
| Performance optimization | Compare Spark plans, partition pruning and shuffle volume | Record timings and bytes scanned on identical inputs and verify equal results |

## Learning extension — AWS

Repeat the storage exercise on S3 using synthetic data. Document access boundaries, lifecycle settings and differences from ADLS Gen2 before adding another platform to the project.
