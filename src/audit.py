
from sqlalchemy import create_engine, text

from src.config import get_database_url



def create_audit_record():
    engine = create_engine(get_database_url(), pool_pre_ping=True)

    try:
        with engine.begin() as connection:

            # Automatically create audit table
            connection.execute(text("""
                CREATE TABLE IF NOT EXISTS pipeline_audit (
                    run_id SERIAL PRIMARY KEY,
                    pipeline_name VARCHAR(100),
                    start_time TIMESTAMP,
                    end_time TIMESTAMP,
                    status VARCHAR(30),
                    customers_processed INTEGER DEFAULT 0,
                    products_processed INTEGER DEFAULT 0,
                    orders_processed INTEGER DEFAULT 0,
                    rejected_orders INTEGER DEFAULT 0,
                    error_message TEXT
                )
            """))

            # Insert audit record
            result = connection.execute(
                text("""
                    INSERT INTO pipeline_audit (
                        pipeline_name, start_time, status
                    )
                    VALUES (
                        :pipeline_name, CURRENT_TIMESTAMP, 'RUNNING'
                    )
                    RETURNING run_id
                """),
                {"pipeline_name": "Ecommerce ETL Pipeline"}
            )

            run_id = result.scalar_one()

        return run_id

    finally:
        engine.dispose()



def update_audit_record(
    run_id,
    status,
    customers=0,
    products=0,
    orders=0,
    rejected=0,
    error_message=None
):

    engine = create_engine(
        get_database_url(),
        pool_pre_ping=True
    )

    try:
        with engine.begin() as connection:

            connection.execute(
                text("""
                    UPDATE pipeline_audit
                    SET
                        end_time = CURRENT_TIMESTAMP,
                        status = :status,
                        customers_processed = :customers,
                        products_processed = :products,
                        orders_processed = :orders,
                        rejected_orders = :rejected,
                        error_message = :error_message
                    WHERE run_id = :run_id
                """),
                {
                    "run_id": run_id,
                    "status": status,
                    "customers": customers,
                    "products": products,
                    "orders": orders,
                    "rejected": rejected,
                    "error_message": error_message
                }
            )

    finally:
        engine.dispose()
