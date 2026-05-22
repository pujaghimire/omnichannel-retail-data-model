with source as (
    select * from {{ ref('legacy_pos_orders') }}
),

renamed as (
    select
        receipt_number as transaction_id,
        cast(transaction_date as timestamp) as transaction_timestamp,
        'in-store' as sales_channel,
        null as email, -- POS doesn't capture email
        loyalty_phone as phone_number,
        item_sku as product_sku,
        cast(amount as numeric) as revenue,
        'paid' as status
    from source
)

select * from renamed