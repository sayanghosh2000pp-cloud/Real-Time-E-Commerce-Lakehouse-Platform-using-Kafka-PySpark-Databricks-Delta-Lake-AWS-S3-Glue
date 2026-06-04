from pyspark.sql.functions import *
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Data_Quality_Checks")

orders_df = spark.read.format("delta").load(config.silver_orders_path)

checks = {
    "null_order_id_count": orders_df.filter(col("order_id").isNull()).count(),
    "null_customer_id_count": orders_df.filter(col("customer_id").isNull()).count(),
    "negative_amount_count": orders_df.filter(col("net_amount") < 0).count(),
    "zero_quantity_count": orders_df.filter(col("quantity") <= 0).count(),
    "duplicate_event_count": orders_df.groupBy("event_id").count().filter(col("count") > 1).count(),
}

failed_checks = {name: value for name, value in checks.items() if value > 0}

print("DATA QUALITY SUMMARY")
for name, value in checks.items():
    print(f"{name}: {value}")

if failed_checks:
    raise Exception(f"Data quality checks failed: {failed_checks}")
else:
    print("All data quality checks passed successfully.")
