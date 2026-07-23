import random
import uuid
from datetime import datetime
from faker import Faker

fake = Faker("en_IN")

CATEGORIES = {
    "Electronics": [
        ("iPhone 16", 89999),
        ("Samsung S25", 79999),
        ("MacBook Air M4", 119999),
        ("Sony Headphones", 12999),
        ("Boat Rockerz", 1999),
    ],
    "Fashion": [
        ("Levi's Jeans", 2999),
        ("Nike Shoes", 5999),
        ("Rare Rabbit Shirt", 2499),
        ("Puma Hoodie", 3499),
    ],
    "Groceries": [
        ("Milk", 60),
        ("Bread", 40),
        ("Rice 5kg", 420),
        ("Eggs", 90),
    ],
    "Home": [
        ("Dining Table", 15999),
        ("Chair", 2499),
        ("Mattress", 12999),
    ],
}

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash on Delivery",
    "Net Banking",
]

ORDER_STATUS = [
    "PLACED",
    "SHIPPED",
    "DELIVERED",
]


def generate_order():
    category = random.choice(list(CATEGORIES.keys()))
    product_name, price = random.choice(CATEGORIES[category])
    quantity = random.randint(1, 5)

    return {
        "order_id": str(uuid.uuid4()),
        "customer_id": f"CUST{random.randint(10000,99999)}",
        "product_id": f"PROD{random.randint(1000,9999)}",
        "product_name": product_name,
        "category": category,
        "quantity": quantity,
        "unit_price": price,
        "total_amount": round(price * quantity, 2),
        "payment_method": random.choice(PAYMENT_METHODS),
        "order_status": random.choice(ORDER_STATUS),
        "customer_name": fake.name(),
        "city": fake.city(),
        "state": fake.state(),
        "timestamp": datetime.utcnow().isoformat()
    }