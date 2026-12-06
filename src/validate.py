
from src.quality_report import generate_quality_report
def validate_data(data):

    customers = data["customers"]
    products = data["products"]
    orders = data["orders"]

    print("\n========== DATA QUALITY CHECKS ==========")

    checks = {
        "Customers dataset is not empty":
            not customers.empty,

        "Products dataset is not empty":
            not products.empty,

        "Orders dataset is not empty":
            not orders.empty,

        "Customer IDs are unique":
            customers["customer_id"].is_unique,

        "Product IDs are unique":
            products["product_id"].is_unique,

        "Order IDs are unique":
            orders["order_id"].is_unique,

        "No missing customer values":
            not customers.isnull().any().any(),

        "No missing product values":
            not products.isnull().any().any(),

        "No missing order values":
            not orders.isnull().any().any(),

        "Order quantities are positive":
            (orders["quantity"] > 0).all(),

        "Product prices are positive":
            (products["price"] > 0).all(),

        "Order unit prices are positive":
            (orders["unit_price"] > 0).all(),

        "Customer references are valid":
            orders["customer_id"].isin(
                customers["customer_id"]
            ).all(),

        "Product references are valid":
            orders["product_id"].isin(
                products["product_id"]
            ).all(),

        "Order dates are valid":
            orders["order_date"].notna().all(),

        "Total amounts are correct":
            (
                orders["total_amount"].round(2)
                ==
                (orders["quantity"] * orders["unit_price"]).round(2)
            ).all()
    }

    passed = 0
    failed = 0

    for check_name, result in checks.items():

        if result:
            print(f"PASS: {check_name}")
            passed += 1
        else:
            print(f"FAIL: {check_name}")
            failed += 1

    print("\n========== QUALITY SUMMARY ==========")
    print("Total checks:", len(checks))
    print("Passed:", passed)
    print("Failed:", failed)

    generate_quality_report(checks)

    if failed > 0:
        raise ValueError("Data quality validation failed!")

    print("\nAll data quality checks passed!")

    return True
