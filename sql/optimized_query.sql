-- Example optimization direction for BigQuery:
-- 1. enforce partition filters early
-- 2. pre-aggregate before expensive joins
-- 3. use approximate distinct counts where precision tradeoffs are acceptable

with filtered_events as (
    select
        user_pseudo_id,
        event_date,
        event_name
    from `analytics.events_*`
    where _table_suffix between format_date('%Y%m%d', date_sub(current_date(), interval 30 day))
      and format_date('%Y%m%d', current_date())
      and event_name in ('purchase', 'generate_lead')
),
daily_rollup as (
    select
        event_date,
        event_name,
        count(*) as event_count,
        approx_count_distinct(user_pseudo_id) as unique_users
    from filtered_events
    group by 1, 2
)
select *
from daily_rollup
order by event_date desc, event_count desc
