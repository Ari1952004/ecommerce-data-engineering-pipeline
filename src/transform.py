
import pandas as pd


def transform_data(data):

    customers = data["customers"].copy()
    products = data["products"].copy()
    orders = data["orders"].copy()

    print("\nStarting data transformation...")

    # 1. Remove duplicate records
    customers.drop_duplicates(
        subset=["customer_id"], inplace=True
    )

    products.drop_duplicates(
        subset=["product_id"], inplace=True
    )

    orders.drop_duplicates(
        subset=["order_id"], inplace=True
    )

    # 2. Handle missing values
    orders.dropna(
        subset=["customer_id", "order_date"],
        inplace=True
    )

    # 3. Remove invalid quantities
    orders = orders[orders["quantity"] > 0]

    # 4. Convert data types
    orders["customer_id"] = orders["customer_id"].astype(int)

    orders["order_date"] = pd.to_datetime(
        orders["order_date"],
        errors="coerce"
    )

    orders["quantity"] = orders["quantity"].astype(int)

    # Remove invalid dates, if any
    orders.dropna(subset=["order_date"], inplace=True)

    # 5. Calculate total amount
    orders["total_amount"] = (
        orders["quantity"] * orders["unit_price"]
    ).round(2)

    # 6. Reset indexes
    customers.reset_index(drop=True, inplace=True)
    products.reset_index(drop=True, inplace=True)
    orders.reset_index(drop=True, inplace=True)

    print("Transformation completed successfully!")

    print("Customers:", len(customers))
    print("Products:", len(products))
    print("Orders:", len(orders))

    return {
        "customers": customers,
        "products": products,
        "orders": orders
    }
