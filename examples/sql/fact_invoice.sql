create table marts.fact_invoice as
select
    invoices.invoice_id,
    customers.customer_id,
    invoices.amount,
    invoices.status
from staging.stg_invoices invoices
join marts.dim_customer customers
    on invoices.customer_id = customers.customer_id;
