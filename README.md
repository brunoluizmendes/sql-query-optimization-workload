# SQL Query Optimization Workload

        SQL tuning portfolio that turns query workload telemetry into an optimization backlog with measurable savings and auditable controls.

        This repository is built as a public consulting portfolio for Upwork and mirrors how a senior data engineer would package a production-facing SMB data ops engagement: small surface area, strong operating model, explicit data contracts, and observability that makes failures auditable.

        ## Outcome

        Shows how to operationalize SQL performance work as a repeatable data product: collect workload stats, validate noisy telemetry, rank tuning opportunities, and publish a backlog with explicit expected savings.

        ## Buyer Focus

        Teams paying too much for analytics queries or fighting slow dashboards that need structured tuning work instead of ad hoc fixes.

        ## Architecture Snapshot

        - Treats query tuning as a pipeline, not a spreadsheet of one-off fixes.
- Validates runtime and cost telemetry before scoring optimization candidates.
- Publishes a clean backlog of high-value tuning opportunities with deterministic keys.

        ## Tech Stack

        - `Python 3.11`
- `dbt + DuckDB local benchmark modeling`
- `Structured workload and event logs`
- `Optimization backlog publishing`
- `BigQuery-oriented deployment story`
- `Terraform for GCP scheduling primitives`
- `GitHub Actions CI`

        ## Core Entities

        - `query_runtime_stats`
- `query_plan_inventory`
- `query_recommendations`

        ## Operational Controls

        - Duplicate query IDs are rejected before benchmark models run.
- Expected savings are preserved in a warehouse-friendly analytics table.
- Operational logs make it obvious whether failures are ingest, validation, dbt, or publish related.

        ## Local Demo

        ```bash
        python -m venv .venv
        source .venv/bin/activate
        python -m pip install --upgrade pip
        python -m pip install -e '.[dev]'
        python -m sql_query_optimization demo
        ```

        The demo performs:

        1. synthetic ingestion into raw operational artifacts
        2. validation and reconciliation into `dbt/runtime_seeds`
        3. `dbt seed`, `dbt run`, and `dbt test` against local DuckDB
        4. publish/outbox generation with run and event logs

        ## Repository Layout

        - `src/sql_query_optimization`: pipeline code, config loading, logging, domain definitions
        - `dbt/`: runnable dbt project using local DuckDB for the demo workflow
        - `infra/terraform/`: minimal deployable baseline for `GCP`
        - `docs/`: architecture notes and operational runbooks
        - `tests/`: unit and smoke coverage for pipeline contracts

        ## Cloud Deployment Story

        The local demo runs entirely on DuckDB. The deployment story maps to BigQuery datasets and scheduled workload collection, with Terraform kept intentionally small and reviewable.

        ## Runbooks Included

        - Refresh workload snapshots after a dashboard rollout or new dbt release.
- Replay a bounded date window when telemetry exports arrive late.
- Review dead-lettered query stats before deciding whether to reprocess or ignore noisy records.
