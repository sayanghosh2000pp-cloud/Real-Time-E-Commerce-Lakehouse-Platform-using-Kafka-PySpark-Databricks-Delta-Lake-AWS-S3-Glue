from pyspark.sql.functions import *
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Gold_Daily_Sales")

orders_df = spark.read.format("delta").load(config.silver_orders_path)

daily_sales_df = (
    orders_df
    .groupBy("order_date")
    .agg(
        countDistinct("order_id").alias("total_orders"),
        countDistinct("customer_id").alias("unique_customers"),
        sum("quantity").alias("total_quantity"),
        round(sum("gross_amount"), 2).alias("gross_revenue"),
        round(sum("discount_amount"), 2).alias("total_discount"),
        round(sum("net_amount"), 2).alias("net_revenue"),
        round(avg("net_amount"), 2).alias("avg_order_value"),
        sum("is_completed_order").alias("completed_orders"),
        sum("is_cancelled_order").alias("cancelled_orders")
    )
    .withColumn("load_timestamp", current_timestamp())
)

(
    daily_sales_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .save(config.gold_daily_sales_path)
)
