# BigQuery Query Optimization Workload

BigQuery optimization portfolio that turns job telemetry, cost monitoring, and tuning recommendations into an auditable backlog with measurable savings.

This repository is built as a public consulting portfolio for Upwork and mirrors how a senior data engineer would package a production-facing BigQuery optimization engagement: explicit job telemetry, clean validation rules, cost-aware modeling, and operational controls that make failures replayable.

## Outcome

Shows how to operationalize BigQuery optimization work as a repeatable data product: ingest job metadata, validate cost and bytes processed signals, rank tuning opportunities, and publish a backlog with deterministic keys and explicit savings.

## Buyer Focus

Teams paying too much for BigQuery, fighting slow dashboards, or needing a structured backlog for query optimization instead of ad hoc tuning.

## Architecture Snapshot

- Simulates ingestion from `INFORMATION_SCHEMA.JOBS`, job metadata, and recommendation outputs.
- Validates duplicate jobs, cost anomalies, and savings overages before analytics models run.
- Publishes a clean optimization backlog with outbox records, run logs, and event logs.

## Tech Stack

- `Python 3.11`
- `dbt + DuckDB local modeling`
- `BigQuery-style job telemetry`
- `Structured run and event logs`
- `Cost monitoring and optimization backlog publishing`
- `Terraform for lightweight GCP scheduling primitives`
- `GitHub Actions CI`

## Core Entities

- `bigquery_job_runtime_stats`
- `bigquery_job_metadata`
- `bigquery_optimization_recommendations`

## Operational Controls

- Duplicate `job_id` values are rejected before dbt models run.
- Expected savings are constrained against observed BigQuery job cost.
- Operational logs make it obvious whether failures are ingest, validation, dbt, or publish related.

## Local Demo

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[dev]'
python -m bigquery_query_optimization demo
```

The demo performs:

1. synthetic ingestion into raw BigQuery job telemetry artifacts
2. validation and reconciliation into `dbt/runtime_seeds`
3. `dbt seed`, `dbt run`, and `dbt test` against local DuckDB
4. publish/outbox generation with run and event logs

## Repository Layout

- `src/bigquery_query_optimization`: pipeline code, config loading, logging, domain definitions
- `dbt/`: runnable dbt project using local DuckDB for the demo workflow
- `infra/terraform/`: minimal deployable baseline for `GCP`
- `docs/`: architecture notes and operational runbooks
- `tests/`: unit and smoke coverage for pipeline contracts

## Cloud Deployment Story

The local demo runs on DuckDB. The deployment story maps to BigQuery datasets, scheduled `INFORMATION_SCHEMA` collection, and cost-monitoring workflows with a small reviewable Terraform surface area.

## Runbooks Included

- Refresh workload snapshots after dashboard launches, BI refactors, or dbt releases.
- Replay a bounded date window when job telemetry lands late.
- Review dead-lettered BigQuery job stats before deciding whether to reprocess or ignore noisy records.
