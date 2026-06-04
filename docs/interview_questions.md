# Interview Questions Based on This Project

## 1. Why did you use Medallion Architecture?
Bronze stores raw data, Silver stores cleaned and validated data, and Gold stores business-ready aggregates. This improves maintainability, data quality, and scalability.

## 2. Why Delta Lake?
Delta Lake provides ACID transactions, schema enforcement, time travel, MERGE, and reliable data management on top of data lake storage.

## 3. What is checkpointing in Structured Streaming?
Checkpointing stores stream progress, offsets, and metadata. It helps the streaming job recover from failures without reprocessing all data.

## 4. What is the use of SCD Type 2?
SCD Type 2 tracks historical changes in dimension data by maintaining effective start date, end date, and current flag.

## 5. Why Kafka?
Kafka is used for real-time event ingestion. It decouples data producers and consumers and supports high-throughput streaming.

## 6. What is the difference between Bronze and Silver?
Bronze contains raw data. Silver contains cleaned, parsed, deduplicated, and business-valid data.

## 7. What is OPTIMIZE?
OPTIMIZE compacts small files into larger files to improve Delta table read performance.

## 8. What is VACUUM?
VACUUM removes old unused files from Delta tables after the retention period.

## 9. How does this project support incremental processing?
Structured Streaming processes only new Kafka events using offsets and checkpoints.

## 10. How can this project be deployed?
It can be deployed on Databricks jobs with notebooks or Python scripts, using S3 as storage and AWS Glue/Athena for cataloging and querying.
