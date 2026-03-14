select
        cast(query_id as varchar) as query_id,
cast(executed_at as timestamp) as executed_at,
cast(runtime_score as double) as runtime_score,
cast(scan_amount as double) as scan_amount,
cast(cost_amount as double) as cost_amount,
cast(warehouse_name as varchar) as warehouse_name
    from {{ ref('query_runtime_stats') }}
