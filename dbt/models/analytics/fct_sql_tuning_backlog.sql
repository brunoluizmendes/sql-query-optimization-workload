with runtime as (
    select query_id, runtime_score, scan_amount, cost_amount, warehouse_name
    from {{ ref('stg_query_runtime_stats') }}
),
plans as (
    select query_id, max(join_count) as join_count, max(filter_count) as filter_count
    from {{ ref('stg_query_plan_inventory') }}
    group by 1
),
recommendations as (
    select query_id, sum(expected_saved_amount) as expected_saved_amount
    from {{ ref('stg_query_recommendations') }}
    group by 1
)
select
    runtime.query_id as business_key,
    runtime.cost_amount as metric_value,
    runtime.runtime_score,
    runtime.scan_amount,
    runtime.cost_amount,
    runtime.warehouse_name,
    coalesce(plans.join_count, 0) as join_count,
    coalesce(plans.filter_count, 0) as filter_count,
    coalesce(recommendations.expected_saved_amount, 0) as expected_saved_amount
from runtime
left join plans using (query_id)
left join recommendations using (query_id)
