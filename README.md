# Real-Time E-Commerce Analytics Lakehouse Platform

## Project Overview
This is a resume-ready Data Engineering project built around a real-time e-commerce order analytics use case.

The project demonstrates how raw order events can be ingested from Kafka, processed using PySpark Structured Streaming, stored in Delta Lake using Medallion Architecture, transformed into clean Silver tables, and finally aggregated into Gold layer tables for analytics and reporting.

## Architecture

E-Commerce Event Generator  
→ Kafka Topic  
→ PySpark Structured Streaming  
→ Delta Lake Bronze Layer  
→ Silver Layer Cleansing & Enrichment  
→ Gold Layer Aggregations  
→ Athena / Databricks SQL Reporting

## Technologies Used
- Python
- PySpark
- Spark SQL
- Kafka
- Databricks
- Delta Lake
- AWS S3
- AWS Glue
- Athena
- Data Warehousing
- Medallion Architecture

## Main Features
- Real-time Kafka producer for order events
- Bronze layer raw ingestion
- Silver layer data cleansing and transformation
- Gold layer business aggregations
- Delta Lake MERGE
- SCD Type 2 customer dimension
- Data quality validation
- Incremental loading
- Checkpointing
- Time Travel examples
- OPTIMIZE and VACUUM examples
- Athena SQL queries

## Resume Description
Developed a real-time E-Commerce Lakehouse Data Platform using Kafka, PySpark Structured Streaming, Databricks, Delta Lake, AWS S3, AWS Glue, and Athena. Implemented Bronze, Silver, and Gold layers using Medallion Architecture, Delta MERGE, SCD Type 2, incremental processing, data quality checks, and business-ready analytics tables.
