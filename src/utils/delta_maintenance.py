from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Delta_Maintenance")

paths = [
    config.silver_orders_path,
    config.gold_daily_sales_path,
    config.gold_product_sales_path,
    config.dim_customer_path
]

for path in paths:
    print(f"Running Delta maintenance for: {path}")

    spark.sql(f"OPTIMIZE delta.`{path}`")
    print("OPTIMIZE completed.")

    spark.sql(f"VACUUM delta.`{path}` RETAIN 168 HOURS")
    print("VACUUM completed.")

    history_df = spark.sql(f"DESCRIBE HISTORY delta.`{path}`")
    history_df.show(truncate=False)
