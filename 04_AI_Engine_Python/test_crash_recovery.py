
from uuid import uuid4

from permission_registry import register_permission

from operation_registry import (
    create_operation,
    get_operation,
    update_operation_status
)

from external_simulator.simulator import (
    execute_external_action
)

from reconciliation_service import (
    reconcile_operation
)


# ==========================================
# TEST CRASH RECOVERY
# ==========================================

def test_recovery_after_external_commit():

    permission_id = f"CRASH_PERMISSION_{uuid4()}"

    # Step 1: Register permission
    register_permission(permission_id)

    # Step 2: Create AEGIS operation
    operation = create_operation(
        agent_id="CRASH_TEST_AGENT",
        permission_id=permission_id
    )

    operation_id = operation["operation_id"]

    # Step 3: Start operation
    update_operation_status(
        operation_id,
        "EXECUTING"
    )

    # Step 4: External system commits the action
    external_result = execute_external_action(
        operation_id=operation_id,
        idempotency_key=f"CRASH_KEY_{operation_id}",
        action="CRASH_RECOVERY_TEST",
        scenario="COMMIT"
    )

    assert external_result["external_response"] == "COMMITTED"

    # Step 5: Simulate AEGIS crash
    # Intentionally do NOT update AEGIS external_outcome.
    # AEGIS database still says NOT_STARTED.

    before_recovery = get_operation(operation_id)

    print("\nBEFORE RECOVERY:")
    print(before_recovery)

    assert before_recovery["status"] == "EXECUTING"
    assert before_recovery["external_outcome"] == "NOT_STARTED"

    # Step 6: Simulate AEGIS restart and reconciliation
    recovery_result = reconcile_operation(operation_id)

    print("\nAFTER RECOVERY:")
    print(recovery_result)

    # Step 7: Verify recovery
    assert recovery_result["status"] == "COMPLETED"
    assert recovery_result["external_outcome"] == "COMMITTED"
    assert recovery_result["reconciliation_status"] == "RECONCILED"

    print("\nCRASH RECOVERY TEST PASSED!")
