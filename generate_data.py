
import pandas as pd
import random
from pathlib import Path
from datetime import datetime, timedelta

random.seed(42)

# Create output directory
output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

# 1. Customers dataset
customers = []

for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "customer_name": f"Customer_{i}",
        "city": random.choice(
            ["Chennai", "Coimbatore", "Bangalore",
             "Mumbai", "Hyderabad"]
        ),
        "email": f"customer{i}@gmail.com"
    })

customers_df = pd.DataFrame(customers)

# 2. Products dataset
products = []

categories = ["Electronics", "Clothing", "Books", "Furniture"]

for i in range(1, 21):
    products.append({
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": random.choice(categories),
        "price": round(random.uniform(100, 5000), 2)
    })

products_df = pd.DataFrame(products)

# 3. Orders dataset
orders = []

start_date = datetime(2026, 1, 1)

for i in range(1, 1001):
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 100),
        "product_id": random.randint(1, 20),
        "order_date": (
            start_date + timedelta(days=random.randint(0, 330))
        ).strftime("%Y-%m-%d"),
        "quantity": random.randint(1, 5),
        "unit_price": round(random.uniform(100, 5000), 2),
        "status": random.choice(
            ["Completed", "Pending", "Cancelled"]
        )
    })

orders_df = pd.DataFrame(orders)

# Introduce intentional data quality issues
orders_df.loc[5, "customer_id"] = None
orders_df.loc[10, "order_date"] = None
orders_df.loc[15, "quantity"] = -2

# Add a duplicate transaction
orders_df = pd.concat(
    [orders_df, orders_df.iloc[[0]]],
    ignore_index=True
)

# Save CSV files
customers_df.to_csv(output_dir / "customers.csv", index=False)
products_df.to_csv(output_dir / "products.csv", index=False)
orders_df.to_csv(output_dir / "orders.csv", index=False)

print("E-commerce datasets generated successfully!")

print("Customers:", len(customers_df))
print("Products:", len(products_df))
print("Orders:", len(orders_df))
