create table marts.dim_customer as
select
    customer_id,
    company_name,
    country
from raw.customers;
