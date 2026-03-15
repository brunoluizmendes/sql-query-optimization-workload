# Architecture

## Objective

BigQuery query optimization portfolio that turns job telemetry and cost monitoring into a ranked backlog with measurable savings and auditable controls.

## Design Notes

- Treats BigQuery optimization as a pipeline, not a spreadsheet of one-off fixes.
- Simulates ingestion from `INFORMATION_SCHEMA.JOBS`, job metadata, and optimization recommendations.
- Validates cost and bytes processed telemetry before publishing a tuning backlog.
- Preserves dead-letter and outbox artifacts so replay and handoff stay operationally clean.

## Local Data Flow

1. Python ingestion writes synthetic BigQuery job telemetry to `artifacts/raw/`.
2. Validation and reconciliation write clean CSVs to `dbt/runtime_seeds/`.
3. dbt builds staging and analytics models on local DuckDB.
4. Publish writes an auditable outbox plus published payloads for the optimization backlog.
5. All steps emit `pipeline_runs`, `pipeline_events`, and `dead_letter` artifacts.

## Why This Matters

The repository is intentionally small enough to review quickly while still exposing the operating model buyers care about: cost visibility, job-level observability, reliable retries, and a clear path from local demo to BigQuery-native deployment.
