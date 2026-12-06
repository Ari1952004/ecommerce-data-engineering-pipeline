
from src.extract import extract_data
from src.transform import transform_data
from src.validate import validate_data
from src.load import load_data
from src.reject_handler import handle_rejected_orders
from src.logger import logger
from src.audit import create_audit_record, update_audit_record


def run_pipeline():

    run_id = None

    customers_count = 0
    products_count = 0
    orders_count = 0
    rejected_count = 0

    try:
        logger.info("========== ETL PIPELINE STARTED ==========")

        # Create audit record
        run_id = create_audit_record()
        logger.info("Pipeline Audit Run ID: %s", run_id)

        # Step 1: Extract
        logger.info("Step 1: Extracting raw data")
        raw_data = extract_data()

        # Step 2: Handle rejected records
        logger.info("Step 2: Handling rejected records")

        valid_orders, rejected_orders = handle_rejected_orders(
            raw_data["orders"]
        )

        raw_data["orders"] = valid_orders

        rejected_count = len(rejected_orders)

        logger.info("Valid orders: %s", len(valid_orders))
        logger.warning("Rejected orders: %s", rejected_count)

        # Step 3: Transform
        logger.info("Step 3: Transforming data")
        cleaned_data = transform_data(raw_data)

        customers_count = len(cleaned_data["customers"])
        products_count = len(cleaned_data["products"])
        orders_count = len(cleaned_data["orders"])

        # Step 4: Validate
        logger.info("Step 4: Validating data")
        validate_data(cleaned_data)

        # Step 5: Load
        logger.info("Step 5: Loading data into PostgreSQL")
        load_data(cleaned_data)

        # Update successful audit record
        update_audit_record(
            run_id=run_id,
            status="SUCCESS",
            customers=customers_count,
            products=products_count,
            orders=orders_count,
            rejected=rejected_count
        )

        logger.info("Audit record updated successfully")
        logger.info("========== PIPELINE COMPLETED SUCCESSFULLY ==========")

    except Exception as error:

        logger.exception("ETL PIPELINE FAILED")

        if run_id is not None:
            try:
                update_audit_record(
                    run_id=run_id,
                    status="FAILED",
                    customers=customers_count,
                    products=products_count,
                    orders=orders_count,
                    rejected=rejected_count,
                    error_message=str(error)
                )

                logger.info("Failed pipeline audit record updated")

            except Exception:
                logger.exception("Could not update pipeline audit record")

        raise


if __name__ == "__main__":
    run_pipeline()
