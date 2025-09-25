import random
import json
from datetime import datetime, timedelta
from pathlib import Path

# Path to your transactional_db.py file
DB_FILE = Path("transactional_db.py")

# Sample data pools
FIRST_NAMES = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry", "Ivy", "Jack",
               "Liam", "Olivia", "Noah", "Emma", "Sophia", "Mason", "James", "Lucas", "Amelia", "Mia"]
LAST_NAMES = ["Johnson", "Smith", "Williams", "Brown", "Taylor", "Miller", "Davis", "Wilson", "Moore", "Anderson",
              "Thomas", "Jackson", "White", "Harris", "Martin", "Thompson", "Garcia", "Martinez", "Clark", "Rodriguez"]

PRODUCT_ADJECTIVES = ["Wireless", "Smart", "Portable", "Gaming", "Bluetooth", "Compact", "Ultra", "Fast", "Eco", "Premium"]
PRODUCT_TYPES = ["Mouse", "Keyboard", "Monitor", "Laptop", "Phone", "Headset", "Speaker", "Cable", "Charger", "Camera"]

ORDER_STATUSES = ["Shipped", "Processing", "Delivered", "Cancelled"]

def random_name():
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"

def random_email(name, idx):
    return f"{name.lower().replace(' ', '.')} {idx}@example.com".replace(" ", "")

def random_product_name():
    return f"{random.choice(PRODUCT_ADJECTIVES)} {random.choice(PRODUCT_TYPES)}"

def generate_mock_data(num_customers=500, num_products=200, num_orders=2000):
    # Generate customers
    customers = {
        f"CUST{1000+i}": {
            "name": (name := random_name()),
            "email": random_email(name, i),
            "phone": f"555-{1000+i}",
        }
        for i in range(num_customers)
    }

    # Generate products
    products = {
        f"SKU{i:04d}": {
            "name": random_product_name(),
            "price": round(random.uniform(5.0, 500.0), 2),
            "stock": random.randint(0, 1000),
        }
        for i in range(1, num_products + 1)
    }

    # Generate orders
    orders = {}
    start_date = datetime(2024, 1, 1)
    for i in range(num_orders):
        order_id = f"ORD{1000+i}"
        customer_id = random.choice(list(customers.keys()))
        order_date = start_date + timedelta(days=random.randint(0, 365))
        num_items = random.randint(1, 5)
        items = random.sample(list(products.keys()), num_items)
        total = sum(products[item]["price"] for item in items)

        orders[order_id] = {
            "customer_id": customer_id,
            "date": order_date.strftime("%Y-%m-%d"),
            "status": random.choice(ORDER_STATUSES),
            "total": round(total, 2),
            "items": items,
        }

    return customers, products, orders


def write_to_file(customers, products, orders):
    def py_dict_str(name, data):
        return f"{name} = " + json.dumps(data, indent=4) + "\n\n"

    content = (
        py_dict_str("CUSTOMERS_TABLE", customers) +
        py_dict_str("ORDERS_TABLE", orders) +
        py_dict_str("PRODUCTS_TABLE", products)
    )

    DB_FILE.write_text(content, encoding="utf-8")
    print(f"✅ Updated {DB_FILE} with {len(customers)} customers, {len(products)} products, {len(orders)} orders.")


if __name__ == "__main__":
    customers, products, orders = generate_mock_data()
    write_to_file(customers, products, orders)
