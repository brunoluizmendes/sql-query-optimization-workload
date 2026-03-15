from __future__ import annotations

SEED_DATA = {
    "bigquery_job_metadata": [
        {
            "cache_hit": "false",
            "captured_at": "2026-03-01T08:01:30",
            "destination_table": "finance.analytics_margin_daily",
            "job_id": "job_us_1001",
            "priority": "INTERACTIVE",
            "project_id": "finance-prod",
            "reservation_name": "prod-analytics",
            "statement_type": "SELECT"
        },
        {
            "cache_hit": "false",
            "captured_at": "2026-03-01T08:06:30",
            "destination_table": "marketing.analytics_campaign_efficiency",
            "job_id": "job_us_1002",
            "priority": "BATCH",
            "project_id": "marketing-prod",
            "reservation_name": "batch-optimization",
            "statement_type": "SELECT"
        }
    ],
    "bigquery_optimization_recommendations": [
        {
            "created_at": "2026-03-01T09:00:00",
            "expected_saved_amount": 2.2,
            "expected_saved_gb": 48.0,
            "job_id": "job_us_1001",
            "recommendation_id": "R-3001",
            "recommendation_type": "partition_filter_enforcement"
        },
        {
            "created_at": "2026-03-01T09:05:00",
            "expected_saved_amount": 7.1,
            "expected_saved_gb": 126.0,
            "job_id": "job_us_1002",
            "recommendation_id": "R-3002",
            "recommendation_type": "materialized_rollup"
        }
    ],
    "bigquery_job_runtime_stats": [
        {
            "bytes_processed_gb": 128.4,
            "cost_amount": 8.4,
            "dashboard_name": "finance_margin_dashboard",
            "executed_at": "2026-03-01T08:00:00",
            "job_id": "job_us_1001",
            "query_hash": "hash_9f0a_margin_daily",
            "slot_ms": 845000
        },
        {
            "bytes_processed_gb": 212.0,
            "cost_amount": 17.2,
            "dashboard_name": "marketing_campaign_efficiency",
            "executed_at": "2026-03-01T08:05:00",
            "job_id": "job_us_1002",
            "query_hash": "hash_22ab_campaign_efficiency",
            "slot_ms": 1590000
        },
        {
            "bytes_processed_gb": 212.0,
            "cost_amount": 17.2,
            "dashboard_name": "marketing_campaign_efficiency",
            "executed_at": "2026-03-01T08:05:00",
            "job_id": "job_us_1002",
            "query_hash": "hash_22ab_campaign_efficiency",
            "slot_ms": 1590000
        }
    ]
}

ENTITY_RULES = {
    "bigquery_job_metadata": {
        "date_field": "captured_at",
        "numeric_fields": [],
        "required_fields": [
            "job_id",
            "project_id",
            "captured_at",
            "statement_type"
        ],
        "unique_field": "job_id"
    },
    "bigquery_optimization_recommendations": {
        "date_field": "created_at",
        "numeric_fields": [
            "expected_saved_amount",
            "expected_saved_gb"
        ],
        "required_fields": [
            "recommendation_id",
            "job_id",
            "created_at",
            "expected_saved_amount"
        ],
        "unique_field": "recommendation_id"
    },
    "bigquery_job_runtime_stats": {
        "date_field": "executed_at",
        "numeric_fields": [
            "bytes_processed_gb",
            "slot_ms",
            "cost_amount"
        ],
        "required_fields": [
            "job_id",
            "executed_at",
            "bytes_processed_gb",
            "cost_amount"
        ],
        "unique_field": "job_id"
    }
}

RELATION_CHECKS = [
    {
        "key": "job_id",
        "left_entity": "bigquery_optimization_recommendations",
        "left_metric": "expected_saved_amount",
        "mode": "less_or_equal",
        "right_entity": "bigquery_job_runtime_stats",
        "right_metric": "cost_amount",
        "tolerance": 0.01
    }
]

PRIMARY_ENTITY = "bigquery_job_runtime_stats"
PUBLISH_TARGET = "bigquery.query_optimization_backlog"
