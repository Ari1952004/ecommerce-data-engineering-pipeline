
from src.audit import create_audit_record, update_audit_record

try:
    # Create a new audit record
    run_id = create_audit_record()

    print(f"Audit record created. Run ID: {run_id}")

    # Simulate pipeline failure
    update_audit_record(
        run_id=run_id,
        status="FAILED",
        error_message="Simulated failure test"
    )

    print("Audit failure status updated successfully!")

except Exception as error:
    print("Audit test failed:", error)
