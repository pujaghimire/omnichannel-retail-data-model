with source as (
    select * from {{ ref('shopify_orders') }}
),

renamed as (
    select
        order_id as transaction_id,
        cast(created_at as timestamp) as transaction_timestamp,
        'online' as sales_channel,
        customer_email as email,
        null as phone_number, -- Shopify doesn't enforce phone
        -- Extracting JSON data with DuckDB-compatible syntax
        json_extract(checkout_payload, '$.sku')::VARCHAR as product_sku,
        json_extract(checkout_payload, '$.price')::NUMERIC as revenue,
        payment_status as status
    from source
)

select * from renamed