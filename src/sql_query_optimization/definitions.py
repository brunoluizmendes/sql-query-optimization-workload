from __future__ import annotations

SEED_DATA = {
    "query_plan_inventory": [
        {
            "captured_at": "2026-03-01T08:01:00",
            "filter_count": 2,
            "join_count": 5,
            "plan_id": "P-2001",
            "plan_shape": "hash_join",
            "query_id": "Q-1001"
        },
        {
            "captured_at": "2026-03-01T08:06:00",
            "filter_count": 1,
            "join_count": 8,
            "plan_id": "P-2002",
            "plan_shape": "nested_loop",
            "query_id": "Q-1002"
        }
    ],
    "query_recommendations": [
        {
            "created_at": "2026-03-01T09:00:00",
            "expected_saved_amount": 2.2,
            "query_id": "Q-1001",
            "recommendation_id": "R-3001",
            "recommendation_type": "partition_pruning"
        },
        {
            "created_at": "2026-03-01T09:05:00",
            "expected_saved_amount": 7.1,
            "query_id": "Q-1002",
            "recommendation_id": "R-3002",
            "recommendation_type": "incremental_refactor"
        }
    ],
    "query_runtime_stats": [
        {
            "cost_amount": 8.4,
            "executed_at": "2026-03-01T08:00:00",
            "query_id": "Q-1001",
            "runtime_score": 18.4,
            "scan_amount": 42.0,
            "warehouse_name": "finance_dashboards"
        },
        {
            "cost_amount": 17.2,
            "executed_at": "2026-03-01T08:05:00",
            "query_id": "Q-1002",
            "runtime_score": 35.1,
            "scan_amount": 86.0,
            "warehouse_name": "marketing_dashboards"
        },
        {
            "cost_amount": 17.2,
            "executed_at": "2026-03-01T08:05:00",
            "query_id": "Q-1002",
            "runtime_score": 35.1,
            "scan_amount": 86.0,
            "warehouse_name": "marketing_dashboards"
        }
    ]
}

ENTITY_RULES = {
    "query_plan_inventory": {
        "date_field": "captured_at",
        "numeric_fields": [
            "join_count",
            "filter_count"
        ],
        "required_fields": [
            "plan_id",
            "query_id",
            "captured_at",
            "join_count"
        ],
        "unique_field": "plan_id"
    },
    "query_recommendations": {
        "date_field": "created_at",
        "numeric_fields": [
            "expected_saved_amount"
        ],
        "required_fields": [
            "recommendation_id",
            "query_id",
            "created_at",
            "expected_saved_amount"
        ],
        "unique_field": "recommendation_id"
    },
    "query_runtime_stats": {
        "date_field": "executed_at",
        "numeric_fields": [
            "runtime_score",
            "scan_amount",
            "cost_amount"
        ],
        "required_fields": [
            "query_id",
            "executed_at",
            "runtime_score",
            "cost_amount"
        ],
        "unique_field": "query_id"
    }
}

RELATION_CHECKS = [
    {
        "key": "query_id",
        "left_entity": "query_recommendations",
        "left_metric": "expected_saved_amount",
        "mode": "less_or_equal",
        "right_entity": "query_runtime_stats",
        "right_metric": "cost_amount",
        "tolerance": 0.01
    }
]

PRIMARY_ENTITY = "query_runtime_stats"
PUBLISH_TARGET = "bigquery.query_tuning_backlog"
