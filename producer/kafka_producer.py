import json
import time

from kafka import KafkaProducer
from producer.order_generator import generate_order

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda x: json.dumps(x).encode("utf-8")
)

TOPIC_NAME = "orders"

print("🚀 Sending orders to Kafka...")

while True:
    order = generate_order()

    producer.send(TOPIC_NAME, value=order)

    print(json.dumps(order, indent=2))

    time.sleep(1)