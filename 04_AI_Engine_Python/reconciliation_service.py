
from datetime import datetime, timezone

from operation_registry import (
    get_operation,
    update_external_outcome,
    update_operation_status
)

from external_simulator.simulator import (
    get_transaction_by_operation
)


# ==========================================
# RECONCILE EXTERNAL OPERATION
# ==========================================

def reconcile_operation(operation_id: str):

    # Step 1: Get AEGIS operation
    operation = get_operation(operation_id)

    if operation is None:
        return None

    # Step 2: Find external transaction
    external_transaction = get_transaction_by_operation(
        operation_id
    )

    # Step 3: No external transaction found
    if external_transaction is None:

        update_external_outcome(
            operation_id,
            "NOT_STARTED"
        )

        final_operation = get_operation(operation_id)

        return {
            "operation_id": operation_id,
            "status": final_operation["status"],
            "external_outcome": "NOT_STARTED",
            "reconciliation_status": "NO_EXTERNAL_TRANSACTION",
            "checked_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

    # Step 4: Read external transaction status
    external_status = external_transaction["status"]

    # Step 5: Map external status
    if external_status == "COMMITTED":
        outcome = "COMMITTED"

    elif external_status == "FAILED":
        outcome = "FAILED"

    else:
        outcome = "UNKNOWN"

    # Step 6: Update external outcome
    updated_operation = update_external_outcome(
        operation_id,
        outcome
    )

    # Step 7: Resolve operation status
    current_status = updated_operation["status"]

    recoverable_statuses = [
        "EXECUTING",
        "REVOCATION_REQUESTED",
        "UNKNOWN"
    ]

    if current_status in recoverable_statuses:

        if outcome == "COMMITTED":

            update_operation_status(
                operation_id,
                "COMPLETED"
            )

        elif outcome == "FAILED":

            update_operation_status(
                operation_id,
                "FAILED"
            )

    # Step 8: Read final operation
    final_operation = get_operation(operation_id)

    return {
        "operation_id": operation_id,
        "status": final_operation["status"],
        "external_outcome": final_operation["external_outcome"],
        "external_transaction_id": external_transaction["transaction_id"],
        "reconciliation_status": "RECONCILED",
        "checked_at": datetime.now(
            timezone.utc
        ).isoformat()
    }
