# Databricks Notebook: Delta Time Travel Examples

silver_path = "s3://ecommerce-lakehouse/silver/orders"

history_df = spark.sql(f"DESCRIBE HISTORY delta.`{silver_path}`")
display(history_df)

version_zero_df = spark.read.format("delta").option("versionAsOf", 0).load(silver_path)
display(version_zero_df.limit(10))

# Example restore command:
# RESTORE TABLE delta.`s3://ecommerce-lakehouse/silver/orders` TO VERSION AS OF 1
