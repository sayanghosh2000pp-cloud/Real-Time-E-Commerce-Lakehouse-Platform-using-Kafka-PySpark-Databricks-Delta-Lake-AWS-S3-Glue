from pyspark.sql.functions import *
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Batch_Silver_Customer_Extract")

orders_df = spark.read.format("delta").load(config.silver_orders_path)

customers_df = (
    orders_df
    .select(
        "customer_id",
        "customer_name",
        "customer_email",
        "customer_city"
    )
    .dropDuplicates(["customer_id"])
    .withColumn("customer_hash", sha2(concat_ws("||", "customer_name", "customer_email", "customer_city"), 256))
    .withColumn("record_created_at", current_timestamp())
)

(
    customers_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .save(config.silver_customers_path)
)
