import random
import uuid
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

PRODUCTS = [
    {"product_id": "P1001", "product_name": "Laptop", "category": "Electronics", "price": 55000},
    {"product_id": "P1002", "product_name": "Mobile", "category": "Electronics", "price": 25000},
    {"product_id": "P1003", "product_name": "Headphones", "category": "Electronics", "price": 2500},
    {"product_id": "P1004", "product_name": "Shoes", "category": "Fashion", "price": 3000},
    {"product_id": "P1005", "product_name": "Backpack", "category": "Fashion", "price": 1500},
    {"product_id": "P1006", "product_name": "Coffee Maker", "category": "Home", "price": 4500},
]

PAYMENT_MODES = ["UPI", "Credit Card", "Debit Card", "Net Banking", "COD"]
ORDER_STATUS = ["PLACED", "SHIPPED", "DELIVERED", "CANCELLED", "RETURNED"]

def generate_order_event() -> dict:
    product = random.choice(PRODUCTS)
    quantity = random.randint(1, 5)
    discount = random.choice([0, 5, 10, 15])
    gross_amount = product["price"] * quantity
    discount_amount = gross_amount * discount / 100
    net_amount = gross_amount - discount_amount

    event_time = datetime.utcnow() - timedelta(seconds=random.randint(0, 300))

    return {
        "event_id": str(uuid.uuid4()),
        "order_id": "ORD-" + str(uuid.uuid4())[:8],
        "customer_id": "CUST-" + str(random.randint(1000, 1050)),
        "customer_name": fake.name(),
        "customer_city": fake.city(),
        "customer_email": fake.email(),
        "product_id": product["product_id"],
        "product_name": product["product_name"],
        "category": product["category"],
        "quantity": quantity,
        "unit_price": product["price"],
        "gross_amount": gross_amount,
        "discount_percent": discount,
        "discount_amount": discount_amount,
        "net_amount": net_amount,
        "payment_mode": random.choice(PAYMENT_MODES),
        "order_status": random.choice(ORDER_STATUS),
        "event_time": event_time.isoformat(),
        "event_date": event_time.date().isoformat(),
        "source_system": "ecommerce_app"
    }
