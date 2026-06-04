from pyspark.sql import SparkSession

def create_spark_session(app_name: str) -> SparkSession:
    """
    Creates SparkSession with Delta Lake support.
    In Databricks, Delta support is already available.
    For local Spark, delta-spark package is required.
    """
    spark = (
        SparkSession.builder
        .appName(app_name)
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.databricks.delta.schema.autoMerge.enabled", "true")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    return spark
