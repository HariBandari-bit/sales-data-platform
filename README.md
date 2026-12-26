# Sales Data Platform

A complete, clear data engineering project structure for Hari.

## Picture
API / CSV / Kafka -> Ingestion (bronze raw) -> Clean + Quality checks -> Warehouse (SQLite locally, Snowflake in cloud) -> dbt models -> Dashboard

## Run it (simple)
```bash
python3 src/ingestion/api_extractor.py
python3 -m unittest discover -s tests -v
```
Output warehouse: `data/warehouse.db`, tables: `bronze_orders`, `stg_orders`, `fct_sales`, `quarantine_orders`.

## Folders
- `src/ingestion/` pull APIs/files/streams, land raw data as-is, idempotent loads
- `src/dags/` Airflow schedules, retries, dependencies, backfill
- `src/transform/models/` dbt SQL: staging, intermediate, marts
- `quality/` contracts and checks: nulls, duplicates, freshness, quarantine bad rows
- `tests/` unit and end-to-end tests
- `infra/` Terraform cloud resources as code
- `monitoring/` alerts and runbook
- `.github/workflows/` CI/CD on every pull request

## Interview line
"I structure a data project so ingestion, transformation, quality, tests, infrastructure and monitoring are separate and clear. Raw data lands first, bad rows go to quarantine, dbt builds trusted models, Airflow schedules it, and tests run in CI before deploy."
