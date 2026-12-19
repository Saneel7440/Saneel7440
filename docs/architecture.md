# How the portfolio works

[Profile](../README.md) · [Roadmap](engineering-roadmap.md)

## Public repository snapshot

The [collector](../scripts/metrics.py) requests the public GitHub endpoint `GET /users/Saneel7440/repos` with owner filtering and 100 records per page. It stops at the first short page and deduplicates by repository ID. Private repositories and forks are excluded. Archived originals and the profile itself count.

| Field | Definition |
| --- | --- |
| Repositories | Unique included IDs |
| Languages | Distinct non-null primary language names |
| Stars | Sum of stargazers_count |
| Forks | Sum of forks_count received by included repositories |
| Date | UTC collection date |

The [renderer](../scripts/dashboard.py) embeds only the date and totals. HTTP errors, malformed fields and empty results stop generation before writing. The date makes stale data visible. Check Actions logs for failed requests or rejected pushes. Pagination is a point-in-time approximation if repositories change during collection.

The [weekly job](../.github/workflows/dashboard.yml) runs Mondays at 04:27 UTC or by manual dispatch on the default branch. Only that workflow needs contents write access. It validates SVGs before committing the dashboard. Branch protection can block direct updates. The [checks workflow](../.github/workflows/checks.yml) uses read access and runs offline.

## Proposed transaction lab

![Medallion flow](../assets/data-pipeline.svg)

Use synthetic events with event ID, transaction ID, source sequence, operation, amount in minor units and event time. Land batch files and Kafka messages in append-only **bronze** Delta tables on ADLS Gen2. Keep source offsets or filenames for replay.

In **silver**, deduplicate event IDs, quarantine conflicting payloads and apply CDC by source sequence. Retain delete markers to prevent stale updates from reviving transactions. For customer history, maintain non-overlapping SCD Type 2 intervals with an exclusive end. Join facts to the customer version valid at event time.

In **gold**, model one fact per transaction and dimensions for customer and date. Recompute affected daily aggregates after corrections. Compare totals to a full batch rebuild before publishing.

Use Airflow for batch dependencies and reconciliation. Track streaming checkpoints separately. Record run IDs, rejected rows, freshness and source-to-target differences. Restrict raw access and expose masked identifiers downstream. These are design goals for the lab.

## Local preview and checks

From the repository root with Python 3.10 or newer, run the offline checks first.

```powershell
python -B -m unittest discover -s scripts
python -B scripts/check.py svg
python -B scripts/check.py links
```

Open README.md in VS Code and press Ctrl+Shift+V. Open SVG files directly in a browser to inspect animation and reduced motion. The following commands use the public API. The second replaces the local dashboard.

```powershell
python -B scripts/metrics.py
python -B scripts/dashboard.py
```

No dependencies or personal token are required. The link checker covers inline local file links and email syntax used in this portfolio.
