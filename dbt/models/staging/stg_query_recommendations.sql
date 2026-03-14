select
        cast(recommendation_id as varchar) as recommendation_id,
cast(query_id as varchar) as query_id,
cast(created_at as timestamp) as created_at,
cast(expected_saved_amount as double) as expected_saved_amount,
cast(recommendation_type as varchar) as recommendation_type
    from {{ ref('query_recommendations') }}
