select
        cast(plan_id as varchar) as plan_id,
cast(query_id as varchar) as query_id,
cast(captured_at as timestamp) as captured_at,
cast(join_count as bigint) as join_count,
cast(filter_count as bigint) as filter_count,
cast(plan_shape as varchar) as plan_shape
    from {{ ref('query_plan_inventory') }}
