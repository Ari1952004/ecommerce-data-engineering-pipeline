
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

from sqlalchemy.exc import OperationalError


attempts = 0


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(OperationalError),
    before_sleep=lambda retry_state: print(
        f"Retrying... Attempt {retry_state.attempt_number + 1}/3"
    ),
    reraise=True
)
def test_database_connection():

    global attempts
    attempts += 1

    print(f"Connection attempt: {attempts}")

    if attempts < 3:
        raise OperationalError(
            "SELECT 1",
            {},
            Exception("Simulated database connection failure")
        )

    print("Database connection successful!")


if __name__ == "__main__":
    test_database_connection()
