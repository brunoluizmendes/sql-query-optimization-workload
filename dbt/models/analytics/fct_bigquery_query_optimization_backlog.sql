with runtime as (
    select job_id, query_hash, bytes_processed_gb, slot_ms, cost_amount, dashboard_name
    from {{ ref('stg_bigquery_job_runtime_stats') }}
),
metadata as (
    select
        job_id,
        project_id,
        statement_type,
        priority,
        destination_table,
        cache_hit,
        reservation_name
    from {{ ref('stg_bigquery_job_metadata') }}
),
recommendations as (
    select
        job_id,
        sum(expected_saved_amount) as expected_saved_amount,
        sum(expected_saved_gb) as expected_saved_gb
    from {{ ref('stg_bigquery_optimization_recommendations') }}
    group by 1
)
select
    runtime.job_id as business_key,
    runtime.cost_amount as metric_value,
    runtime.query_hash,
    runtime.bytes_processed_gb,
    runtime.slot_ms,
    runtime.cost_amount,
    runtime.dashboard_name,
    metadata.project_id,
    metadata.statement_type,
    metadata.priority,
    metadata.destination_table,
    metadata.cache_hit,
    metadata.reservation_name,
    coalesce(recommendations.expected_saved_amount, 0) as expected_saved_amount,
    coalesce(recommendations.expected_saved_gb, 0) as expected_saved_gb,
    case
        when runtime.bytes_processed_gb > 0 then round(runtime.cost_amount / runtime.bytes_processed_gb, 4)
        else 0
    end as cost_per_gb
from runtime
left join metadata using (job_id)
left join recommendations using (job_id)
