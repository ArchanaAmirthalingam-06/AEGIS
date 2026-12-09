from uuid import uuid4
from external_simulator.simulator import (
    execute_external_action
)

from reconciliation_service import (
    reconcile_operation
)

from operation_registry import (
    create_operation,
    get_operation,
    update_operation_status,
    update_external_outcome
)

from permission_registry import (
    register_permission
)


def test_reconciliation_after_response_lost():

    permission_id = f"TEST_RECON_PERMISSION_{uuid4()}"

    register_permission(permission_id)

    operation = create_operation(
        agent_id="TEST_AGENT_001",
        permission_id=permission_id
    )

    operation_id = operation["operation_id"]

    update_operation_status(
        operation_id,
        "EXECUTING"
    )

    execute_external_action(
        operation_id=operation_id,
        idempotency_key=f"KEY_{operation_id}",
        action="TEST_PAYMENT",
        scenario="RESPONSE_LOST"
    )

    update_external_outcome(
        operation_id,
        "UNKNOWN"
    )

    update_operation_status(
        operation_id,
        "UNKNOWN"
    )

    result = reconcile_operation(operation_id)

    assert result["external_outcome"] == "COMMITTED"
    assert result["status"] == "COMPLETED"
    assert result["reconciliation_status"] == "RECONCILED"


# ==========================================
# TEST EXTERNAL TIMEOUT
# ==========================================

def test_reconciliation_after_timeout():

    permission_id = f"TEST_TIMEOUT_PERMISSION_{uuid4()}"

    register_permission(permission_id)

    operation = create_operation(
        agent_id="TEST_TIMEOUT_AGENT",
        permission_id=permission_id
    )

    operation_id = operation["operation_id"]

    update_operation_status(
        operation_id,
        "EXECUTING"
    )

    # Simulate timeout before external transaction creation
    response = execute_external_action(
        operation_id=operation_id,
        idempotency_key=f"TIMEOUT_{operation_id}",
        action="TEST_PAYMENT",
        scenario="TIMEOUT"
    )

    assert response["external_response"] == "TIMEOUT"
    assert response["transaction_id"] is None

    # Reconcile the operation
    result = reconcile_operation(operation_id)

    print("\nTIMEOUT RECONCILIATION RESULT:")
    print(result)

    assert result["external_outcome"] == "NOT_STARTED"
    assert result["status"] == "EXECUTING"
    assert result["reconciliation_status"] == "NO_EXTERNAL_TRANSACTION"

    # Verify database state
    final_operation = get_operation(operation_id)

    assert final_operation["external_outcome"] == "NOT_STARTED"
    assert final_operation["status"] == "EXECUTING"
