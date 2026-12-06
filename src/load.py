

from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

from src.config import get_database_url

PROJECT_DIR = Path(__file__).resolve().parent.parent


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(OperationalError),
    before_sleep=lambda retry_state: print(
        f"Database connection failed. Retrying attempt "
        f"{retry_state.attempt_number + 1}/3..."
    ),
    reraise=True
)


def load_data(data):

    print("\n========== INCREMENTAL DATABASE LOADING ==========")

    engine = create_engine(
        get_database_url(),
        pool_pre_ping=True
    )

    tables = {
        "customers": ["customer_id", "customer_name", "city", "email"],
        "products": ["product_id", "product_name", "category", "price"],
        "orders": [
            "order_id", "customer_id", "product_id",
            "order_date", "quantity", "unit_price",
            "status", "total_amount"
        ]
    }

    try:
        with engine.begin() as connection:

            schema_file = PROJECT_DIR / "sql" / "schema.sql"
            schema = schema_file.read_text(encoding="utf-8")

            for statement in schema.split(";"):
                if statement.strip():
                    connection.execute(text(statement))

            for table, columns in tables.items():

                df = data[table]
                inserted = 0

                for _, row in df.iterrows():

                    column_names = ", ".join(columns)
                    placeholders = ", ".join(
                        f":{column}" for column in columns
                    )

                    query = text(f"""
                        INSERT INTO {table} ({column_names})
                        VALUES ({placeholders})
                        ON CONFLICT DO NOTHING
                    """)

                    result = connection.execute(
                        query,
                        row[columns].to_dict()
                    )

                    inserted += result.rowcount

                print(f"{table}: {inserted} new records inserted")

        print("Incremental loading completed successfully!")

    except Exception as error:
        print("Database loading failed:", error)
        raise

    finally:
        engine.dispose()
