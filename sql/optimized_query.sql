-- Example optimization direction for the portfolio:
-- 1. push filters before joins
-- 2. aggregate once, not repeatedly per dashboard widget
-- 3. materialize expensive intermediate results incrementally

with filtered_orders as (
    select customer_id, order_date, gross_amount
    from analytics.orders
    where order_date >= current_date - interval '30 day'
),
customer_revenue as (
    select customer_id, sum(gross_amount) as revenue_amount
    from filtered_orders
    group by 1
)
select *
from customer_revenue
where revenue_amount > 1000
