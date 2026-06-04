# Databricks Notebook: Project Setup

spark.sql("CREATE DATABASE IF NOT EXISTS ecommerce_lakehouse")

spark.sql("""
CREATE TABLE IF NOT EXISTS ecommerce_lakehouse.bronze_orders
USING DELTA
LOCATION 's3://ecommerce-lakehouse/bronze/orders'
""")

spark.sql("""
CREATE TABLE IF NOT EXISTS ecommerce_lakehouse.silver_orders
USING DELTA
LOCATION 's3://ecommerce-lakehouse/silver/orders'
""")

spark.sql("""
CREATE TABLE IF NOT EXISTS ecommerce_lakehouse.gold_daily_sales
USING DELTA
LOCATION 's3://ecommerce-lakehouse/gold/daily_sales'
""")

spark.sql("""
CREATE TABLE IF NOT EXISTS ecommerce_lakehouse.gold_product_sales
USING DELTA
LOCATION 's3://ecommerce-lakehouse/gold/product_sales'
""")

display(spark.sql("SHOW TABLES IN ecommerce_lakehouse"))
