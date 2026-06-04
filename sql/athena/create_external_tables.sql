-- These are sample Athena external table definitions.
-- In real project, AWS Glue Crawler can create these tables automatically.

CREATE EXTERNAL TABLE IF NOT EXISTS ecommerce_gold_daily_sales (
    order_date date,
    total_orders bigint,
    unique_customers bigint,
    total_quantity bigint,
    gross_revenue double,
    total_discount double,
    net_revenue double,
    avg_order_value double,
    completed_orders bigint,
    cancelled_orders bigint,
    load_timestamp timestamp
)
STORED AS PARQUET
LOCATION 's3://ecommerce-lakehouse/gold/daily_sales/';

CREATE EXTERNAL TABLE IF NOT EXISTS ecommerce_gold_product_sales (
    product_id string,
    product_name string,
    category string,
    order_count bigint,
    units_sold bigint,
    total_sales double,
    avg_unit_price double,
    category_sales_rank int,
    load_timestamp timestamp
)
STORED AS PARQUET
LOCATION 's3://ecommerce-lakehouse/gold/product_sales/';
