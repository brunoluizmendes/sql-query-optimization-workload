select
    cast(job_id as varchar) as job_id,
    cast(project_id as varchar) as project_id,
    cast(captured_at as timestamp) as captured_at,
    cast(statement_type as varchar) as statement_type,
    cast(priority as varchar) as priority,
    cast(destination_table as varchar) as destination_table,
    cast(cache_hit as boolean) as cache_hit,
    cast(reservation_name as varchar) as reservation_name
from {{ ref('bigquery_job_metadata') }}
