# Metadata Catalog

## Datasets

### customers

- rows: 3

- customer_id: non_null=3, null=0, distinct=3
- company_name: non_null=3, null=0, distinct=3
- country: non_null=3, null=0, distinct=2

### invoices

- rows: 3

- invoice_id: non_null=3, null=0, distinct=3
- customer_id: non_null=3, null=0, distinct=3
- amount: non_null=3, null=0, distinct=3
- status: non_null=3, null=0, distinct=3

## SQL Lineage

- dim_customer.sql: raw.customers -> marts.dim_customer
- fact_invoice.sql: marts.dim_customer, staging.stg_invoices -> marts.fact_invoice
- mart_customer_revenue.sql: marts.dim_customer, staging.stg_invoices -> marts.mart_customer_revenue
- stg_invoices.sql: raw.invoices -> staging.stg_invoices
