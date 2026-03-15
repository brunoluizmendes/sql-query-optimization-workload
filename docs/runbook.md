# Runbook

## Day-2 Operations

- Refresh job telemetry snapshots after dashboard changes, BI rollout, or dbt release cycles.
- Replay a bounded date window when `INFORMATION_SCHEMA.JOBS` exports arrive late.
- Review dead-lettered job stats before deciding whether to reprocess or ignore noisy records.
- Validate that expected savings still fit within recent BigQuery job cost ranges before publishing.

## Standard Recovery Flow

1. Inspect `artifacts/ops/pipeline_runs.jsonl` and `pipeline_events.jsonl`.
2. Confirm whether failures are ingest, validation, dbt, or publish related.
3. Review `dead_letter.jsonl` for rejected job records and root-cause tags.
4. Re-run the affected command or a bounded `backfill` after applying the fix.
5. Validate downstream row counts, expected savings, and publish targets before closing the incident.
