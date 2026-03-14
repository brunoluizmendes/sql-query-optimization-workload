# Architecture

        ## Objective

        SQL tuning portfolio that turns query workload telemetry into an optimization backlog with measurable savings and auditable controls.

        ## Design Notes

        - Treats query tuning as a pipeline, not a spreadsheet of one-off fixes.
- Validates runtime and cost telemetry before scoring optimization candidates.
- Publishes a clean backlog of high-value tuning opportunities with deterministic keys.

        ## Local Data Flow

        1. Python ingestion writes raw JSONL artifacts to `artifacts/raw/`.
        2. Validation and reconciliation write clean CSVs to `dbt/runtime_seeds/`.
        3. dbt builds staging and analytics models on local DuckDB.
        4. Publish writes an auditable outbox plus published payloads.
        5. All steps emit `pipeline_runs`, `pipeline_events`, and `dead_letter` artifacts.

        ## Why This Matters

        The repository is intentionally small enough to review quickly while still exposing the operating model clients usually care about: reliable retries, clean reconciliation points, and a clear handover path to managed cloud services.
