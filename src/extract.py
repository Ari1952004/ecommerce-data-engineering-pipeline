
import pandas as pd
from pathlib import Path


def extract_data():
    """
    Extract raw CSV datasets from the data/raw directory.
    """

    # Locate project directory
    project_dir = Path(__file__).resolve().parent.parent
    raw_dir = project_dir / "data" / "raw"

    # Dataset paths
    customers_path = raw_dir / "customers.csv"
    products_path = raw_dir / "products.csv"
    orders_path = raw_dir / "orders.csv"

    # Check files
    for file_path in [customers_path, products_path, orders_path]:
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

    # Read CSV files
    customers = pd.read_csv(customers_path)
    products = pd.read_csv(products_path)
    orders = pd.read_csv(orders_path)

    print("Extraction completed successfully!")

    print("Customers:", customers.shape)
    print("Products:", products.shape)
    print("Orders:", orders.shape)

    return {
        "customers": customers,
        "products": products,
        "orders": orders
    }


if __name__ == "__main__":
    extract_data()
