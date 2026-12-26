-- dbt staging: clean names/types, one row per order
select order_id, customer_id, amount, order_date from {{ source("bronze","orders") }} where amount >= 0
