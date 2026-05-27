create or replace view staging.stg_invoices as
select
    invoice_id,
    customer_id,
    amount,
    status
from raw.invoices;
