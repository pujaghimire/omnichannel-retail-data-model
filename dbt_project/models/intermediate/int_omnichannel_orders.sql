with online_orders as (
    select * from {{ ref('stg_shopify_orders') }}
),

in_store_orders as (
    select * from {{ ref('stg_legacy_pos_orders') }}
),

unioned as (
    select * from online_orders
    union all
    select * from in_store_orders
)

select * from unioned