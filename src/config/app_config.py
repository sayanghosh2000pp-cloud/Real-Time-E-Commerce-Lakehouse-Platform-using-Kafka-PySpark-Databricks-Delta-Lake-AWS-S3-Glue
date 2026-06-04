from dataclasses import dataclass

@dataclass
class AppConfig:
    kafka_bootstrap_servers: str = "localhost:9092"
    orders_topic: str = "ecommerce_orders"
    customers_topic: str = "ecommerce_customers"

    bronze_orders_path: str = "s3://ecommerce-lakehouse/bronze/orders"
    silver_orders_path: str = "s3://ecommerce-lakehouse/silver/orders"
    silver_customers_path: str = "s3://ecommerce-lakehouse/silver/customers"
    gold_daily_sales_path: str = "s3://ecommerce-lakehouse/gold/daily_sales"
    gold_product_sales_path: str = "s3://ecommerce-lakehouse/gold/product_sales"
    dim_customer_path: str = "s3://ecommerce-lakehouse/gold/dim_customer"

    checkpoint_base_path: str = "s3://ecommerce-lakehouse/checkpoints"

    @property
    def bronze_checkpoint(self) -> str:
        return f"{self.checkpoint_base_path}/bronze/orders"

    @property
    def silver_checkpoint(self) -> str:
        return f"{self.checkpoint_base_path}/silver/orders"

    @property
    def gold_checkpoint(self) -> str:
        return f"{self.checkpoint_base_path}/gold/orders"
