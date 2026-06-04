from pyspark.sql.functions import *
from pyspark.sql.types import *
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Silver_Clean_Orders")

bronze_stream = (
    spark.readStream
    .format("delta")
    .load(config.bronze_orders_path)
)

clean_orders = (
    bronze_stream
    .select("parsed_json.*", "ingestion_timestamp", "kafka_timestamp")
    .filter(col("order_id").isNotNull())
    .filter(col("customer_id").isNotNull())
    .filter(col("product_id").isNotNull())
    .filter(col("quantity") > 0)
    .filter(col("net_amount") >= 0)
    .withColumn("event_timestamp", to_timestamp(col("event_time")))
    .withColumn("order_date", to_date(col("event_timestamp")))
    .withColumn("order_year", year(col("order_date")))
    .withColumn("order_month", month(col("order_date")))
    .withColumn("is_completed_order", when(col("order_status").isin("DELIVERED", "SHIPPED"), lit(1)).otherwise(lit(0)))
    .withColumn("is_cancelled_order", when(col("order_status").isin("CANCELLED", "RETURNED"), lit(1)).otherwise(lit(0)))
    .withColumn("record_created_at", current_timestamp())
    .dropDuplicates(["event_id"])
)

query = (
    clean_orders.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", config.silver_checkpoint)
    .partitionBy("order_date")
    .start(config.silver_orders_path)
)

query.awaitTermination()
