select
    cast(job_id as varchar) as job_id,
    cast(query_hash as varchar) as query_hash,
    cast(executed_at as timestamp) as executed_at,
    cast(bytes_processed_gb as double) as bytes_processed_gb,
    cast(slot_ms as double) as slot_ms,
    cast(cost_amount as double) as cost_amount,
    cast(dashboard_name as varchar) as dashboard_name
from {{ ref('bigquery_job_runtime_stats') }}
