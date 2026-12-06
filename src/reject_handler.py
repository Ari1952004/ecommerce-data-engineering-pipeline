

from pathlib import Path
import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent
REJECT_DIR = PROJECT_DIR / "data" / "rejected"

REJECT_DIR.mkdir(parents=True, exist_ok=True)


def handle_rejected_orders(orders):

    orders = orders.copy()

    print("\n========== REJECTED RECORD HANDLING ==========")

    # Detect duplicate order IDs
    duplicate_mask = orders["order_id"].duplicated(keep="first")

    # Identify invalid records
    invalid_mask = (
        orders["order_id"].isna()
        | duplicate_mask
        | orders["customer_id"].isna()
        | orders["product_id"].isna()
        | orders["order_date"].isna()
        | orders["quantity"].isna()
        | (orders["quantity"] <= 0)
        | orders["unit_price"].isna()
        | (orders["unit_price"] <= 0)
    )

    rejected = orders[invalid_mask].copy()
    valid = orders[~invalid_mask].copy()

    def get_reason(row, is_duplicate):

        reasons = []

        if pd.isna(row["order_id"]):
            reasons.append("Missing order ID")

        if is_duplicate:
            reasons.append("Duplicate order ID")

        if pd.isna(row["customer_id"]):
            reasons.append("Missing customer ID")

        if pd.isna(row["product_id"]):
            reasons.append("Missing product ID")

        if pd.isna(row["order_date"]):
            reasons.append("Missing order date")

        if pd.isna(row["quantity"]) or row["quantity"] <= 0:
            reasons.append("Invalid quantity")

        if pd.isna(row["unit_price"]) or row["unit_price"] <= 0:
            reasons.append("Invalid unit price")

        return ", ".join(reasons)

    if not rejected.empty:

        rejected["rejection_reason"] = rejected.apply(
            lambda row: get_reason(
                row, duplicate_mask.loc[row.name]
            ),
            axis=1
        )

        report_file = REJECT_DIR / "rejected_orders.csv"

        rejected.to_csv(report_file, index=False)

        print("Rejected records:", len(rejected))
        print("Rejected file:", report_file)

    else:
        print("No rejected records found.")

    print("Valid records:", len(valid))

    print("\n========== REJECTION SUMMARY ==========")

    if not rejected.empty:
        print(rejected["rejection_reason"].value_counts())

    return valid, rejected
