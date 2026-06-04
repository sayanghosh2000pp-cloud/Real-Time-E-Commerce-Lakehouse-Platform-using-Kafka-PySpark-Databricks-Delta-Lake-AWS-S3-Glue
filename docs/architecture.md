# Architecture Explanation

## 1. Data Generation
Synthetic e-commerce order events are generated using Python Faker library.

## 2. Kafka Ingestion
Order events are published into Kafka topic `ecommerce_orders`.

## 3. Bronze Layer
Raw Kafka messages are ingested using PySpark Structured Streaming and stored as Delta tables.

## 4. Silver Layer
Raw JSON is parsed, cleaned, type-casted, deduplicated, and validated.

## 5. Gold Layer
Business-level aggregation tables are created:
- Daily Sales
- Product Sales
- Customer Dimension

## 6. Data Quality
Data quality checks are performed for nulls, duplicates, invalid amounts, and invalid quantities.

## 7. Reporting
Gold layer data can be queried using Databricks SQL or AWS Athena.
