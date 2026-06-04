from delta.tables import DeltaTable
from pyspark.sql.functions import *
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("SCD2_Customer_Dimension")

source_customers = (
    spark.read.format("delta").load(config.silver_customers_path)
    .withColumn("effective_start_date", current_date())
    .withColumn("effective_end_date", lit("9999-12-31").cast("date"))
    .withColumn("is_current", lit(True))
)

if not DeltaTable.isDeltaTable(spark, config.dim_customer_path):
    (
        source_customers.write
        .format("delta")
        .mode("overwrite")
        .save(config.dim_customer_path)
    )
else:
    target = DeltaTable.forPath(spark, config.dim_customer_path)

    changed_records = (
        source_customers.alias("src")
        .join(
            target.toDF().filter("is_current = true").alias("tgt"),
            on="customer_id",
            how="inner"
        )
        .filter(col("src.customer_hash") != col("tgt.customer_hash"))
        .select("src.*")
    )

    target.alias("tgt").merge(
        changed_records.alias("src"),
        "tgt.customer_id = src.customer_id AND tgt.is_current = true"
    ).whenMatchedUpdate(set={
        "effective_end_date": "date_sub(current_date(), 1)",
        "is_current": "false"
    }).execute()

    new_or_changed = (
        source_customers.alias("src")
        .join(
            target.toDF().filter("is_current = true").alias("tgt"),
            on="customer_id",
            how="left"
        )
        .filter("tgt.customer_id IS NULL OR src.customer_hash != tgt.customer_hash")
        .select("src.*")
    )

    (
        new_or_changed.write
        .format("delta")
        .mode("append")
        .save(config.dim_customer_path)
    )
