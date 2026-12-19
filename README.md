![Saneel Godage • Data Engineering Command Center](assets/banner.svg)

# Saneel Godage

**Data engineering · Pipeline validation · Cloud data quality**<br>
Bengaluru, India · [Email me](mailto:saneelgodage0@gmail.com) · [Architecture](docs/architecture.md) · [Roadmap](docs/engineering-roadmap.md)

I use Python, SQL and PySpark to answer a practical question about data pipelines. **Can we account for every record from source to target?** My background is in ETL automation at NMBR System, where I used reconciliation, transformation checks and pipeline logs to investigate discrepancies.

## Selected work

### Repository analytics · In progress

[Python ingestion](scripts/metrics.py) → [SVG renderer](scripts/dashboard.py) → [Scheduled refresh](.github/workflows/dashboard.yml)

The first snapshot is complete. The pipeline reads public GitHub metadata, removes forks and duplicate IDs, and renders the totals below. Scheduled publishing still needs its first hosted run.

![Public repository totals, distinct primary languages, stars and forks received](assets/engineering-dashboard.svg)

Counts include this profile and exclude forked repositories. Languages count distinct primary languages reported by GitHub. [How the snapshot works](docs/architecture.md)

### Pipeline validation · Completed checks

Two examples from my ETL automation work. These are experience summaries with no client code or datasets attached.

- **Banking transactions** — Reconciled batch and incremental loads across staging and target tables. Used SQL joins and window functions to investigate mismatches, checked change data capture (CDC) and verified PySpark transformations in Databricks.
- **Healthcare claims** — Checked patient and provider relationships, duplicates, missing values and masking. Validated historical changes in slowly changing dimensions (SCD Type 2) and automated regression checks with Python and Pytest.

### Transaction lakehouse · Planned

I’m designing a lab to compare batch and streaming results for the same synthetic transactions. The key test is whether replaying a late correction changes a daily total exactly once.

![Batch and streaming inputs pass through bronze raw events, silver validated records and gold marts with quality checks and lineage](assets/data-pipeline.svg)

[Explore the design](docs/architecture.md) · [See the acceptance tests](docs/engineering-roadmap.md)

## Technology map

![Technology groups by portfolio code, validation experience and learning goals](assets/technology-map.svg)

**In this repository** — Python, Git and GitHub Actions for CI/CD.<br>
**In validation work** — SQL, PySpark, Apache Spark, Azure Data Factory, Azure Databricks, ADLS Gen2, Delta Lake and Snowflake.<br>
**Learning** — AWS, Kafka, Airflow, dbt and Docker for streaming, orchestration and reproducible deployments.

## Background

**ETL Automation Test Engineer · NMBR System**<br>
3.3 years in ETL testing, data validation and automation. Built reusable Python checks for SQL results and REST APIs, with Pytest regression tests and Allure reporting.

**Bachelor’s degree · Computer Science / Engineering**<br>
S.B. Patil College of Engineering, Indapur, Maharashtra, India
