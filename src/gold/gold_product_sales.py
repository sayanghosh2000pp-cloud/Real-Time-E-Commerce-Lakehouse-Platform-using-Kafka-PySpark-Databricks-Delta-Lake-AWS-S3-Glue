from pyspark.sql.functions import *
from pyspark.sql.window import Window
from src.config.app_config import AppConfig
from src.utils.spark_session import create_spark_session

config = AppConfig()
spark = create_spark_session("Gold_Product_Sales")

orders_df = spark.read.format("delta").load(config.silver_orders_path)

product_sales = (
    orders_df
    .groupBy("product_id", "product_name", "category")
    .agg(
        countDistinct("order_id").alias("order_count"),
        sum("quantity").alias("units_sold"),
        round(sum("net_amount"), 2).alias("total_sales"),
        round(avg("unit_price"), 2).alias("avg_unit_price")
    )
)

rank_window = Window.partitionBy("category").orderBy(col("total_sales").desc())

product_sales_ranked = (
    product_sales
    .withColumn("category_sales_rank", dense_rank().over(rank_window))
    .withColumn("load_timestamp", current_timestamp())
)

(
    product_sales_ranked.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .save(config.gold_product_sales_path)
)
