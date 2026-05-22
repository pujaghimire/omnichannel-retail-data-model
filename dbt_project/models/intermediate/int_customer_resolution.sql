with all_orders as (
    select * from {{ ref('int_omnichannel_orders') }}
),

-- We generate a surrogate key using dbt_utils (or just an MD5 hash) 
-- to create a single ID for a customer, regardless of channel
customer_profiles as (
    select distinct
        -- If we have an email, hash it. If not, hash the phone number.
        coalesce(email, phone_number) as raw_identifier,
        email,
        phone_number,
        min(transaction_timestamp) as first_purchase_date
    from all_orders
    group by 1, 2, 3
)

select 
    -- Creating a unique hash for the customer
    md5(cast(raw_identifier as string)) as global_customer_id,
    email,
    phone_number,
    first_purchase_date
from customer_profiles