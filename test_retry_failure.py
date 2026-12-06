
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
def simulate_database_failure():

    global attempts
    attempts += 1

    print(f"Database connection attempt: {attempts}")

    raise OperationalError(
        "SELECT 1",
        {},
        Exception("Simulated database unavailable")
    )


if __name__ == "__main__":

    try:
        simulate_database_failure()

    except OperationalError:
        print("\nDatabase connection failed after 3 attempts.")
        print("Retry mechanism stopped successfully.")
