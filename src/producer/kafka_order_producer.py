import json
import time
from kafka import KafkaProducer
from src.config.app_config import AppConfig
from src.data_generator.generate_orders import generate_order_event

def create_producer(config: AppConfig) -> KafkaProducer:
    return KafkaProducer(
        bootstrap_servers=config.kafka_bootstrap_servers,
        value_serializer=lambda record: json.dumps(record).encode("utf-8"),
        key_serializer=lambda key: key.encode("utf-8")
    )

def run_producer(total_events: int = 1000, sleep_seconds: float = 0.5) -> None:
    config = AppConfig()
    producer = create_producer(config)

    for i in range(total_events):
        event = generate_order_event()
        producer.send(
            topic=config.orders_topic,
            key=event["order_id"],
            value=event
        )
        print(f"Produced event {i + 1}: {event['order_id']} - {event['net_amount']}")
        time.sleep(sleep_seconds)

    producer.flush()
    producer.close()

if __name__ == "__main__":
    run_producer(total_events=500, sleep_seconds=0.2)
