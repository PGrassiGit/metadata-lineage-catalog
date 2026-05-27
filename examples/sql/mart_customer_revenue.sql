create table marts.mart_customer_revenue as
select
    customers.customer_id,
    customers.company_name,
    sum(invoices.amount) as billed_amount
from staging.stg_invoices invoices
join marts.dim_customer customers
    on invoices.customer_id = customers.customer_id
group by customers.customer_id, customers.company_name;
