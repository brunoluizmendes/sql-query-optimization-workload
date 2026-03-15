select
    cast(recommendation_id as varchar) as recommendation_id,
    cast(job_id as varchar) as job_id,
    cast(created_at as timestamp) as created_at,
    cast(expected_saved_amount as double) as expected_saved_amount,
    cast(expected_saved_gb as double) as expected_saved_gb,
    cast(recommendation_type as varchar) as recommendation_type
from {{ ref('bigquery_optimization_recommendations') }}
