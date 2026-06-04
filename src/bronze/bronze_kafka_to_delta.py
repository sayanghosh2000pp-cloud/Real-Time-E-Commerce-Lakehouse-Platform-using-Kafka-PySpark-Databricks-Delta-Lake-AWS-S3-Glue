from pyspark.sql.functions import col, current_timestamp, from_json
from pyspark.sql.types import *
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Bronze_Kafka_To_Delta")

order_schema = StructType([
    StructField("event_id", StringType()),
    StructField("order_id", StringType()),
    StructField("customer_id", StringType()),
    StructField("customer_name", StringType()),
    StructField("customer_city", StringType()),
    StructField("customer_email", StringType()),
    StructField("product_id", StringType()),
    StructField("product_name", StringType()),
    StructField("category", StringType()),
    StructField("quantity", IntegerType()),
    StructField("unit_price", DoubleType()),
    StructField("gross_amount", DoubleType()),
    StructField("discount_percent", DoubleType()),
    StructField("discount_amount", DoubleType()),
    StructField("net_amount", DoubleType()),
    StructField("payment_mode", StringType()),
    StructField("order_status", StringType()),
    StructField("event_time", StringType()),
    StructField("event_date", StringType()),
    StructField("source_system", StringType())
])

raw_kafka_df = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", config.kafka_bootstrap_servers)
    .option("subscribe", config.orders_topic)
    .option("startingOffsets", "latest")
    .load()
)

bronze_df = (
    raw_kafka_df
    .select(
        col("key").cast("string").alias("message_key"),
        col("value").cast("string").alias("raw_json"),
        col("topic"),
        col("partition"),
        col("offset"),
        col("timestamp").alias("kafka_timestamp")
    )
    .withColumn("parsed_json", from_json(col("raw_json"), order_schema))
    .withColumn("ingestion_timestamp", current_timestamp())
)

query = (
    bronze_df.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", config.bronze_checkpoint)
    .partitionBy("topic")
    .start(config.bronze_orders_path)
)

query.awaitTermination()
