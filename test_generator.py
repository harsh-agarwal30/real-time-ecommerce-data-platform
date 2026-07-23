from producer.order_generator import generate_order
import json

for _ in range(5):
    print(json.dumps(generate_order(), indent=4))
