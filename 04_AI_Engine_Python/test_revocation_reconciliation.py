
from uuid import uuid4

from permission_registry import (
    register_permission,
    revoke_permission_and_update_operations
)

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
# TEST REVOCATION DURING EXECUTION
# ==========================================

def test_revocation_during_external_execution():

    permission_id = f"REVOCATION_PERMISSION_{uuid4()}"

    # Step 1: Register permission
    register_permission(permission_id)

    # Step 2: Create operation
    operation = create_operation(
        agent_id="REVOCATION_TEST_AGENT",
        permission_id=permission_id
    )

    operation_id = operation["operation_id"]

    # Step 3: Start execution
    update_operation_status(
        operation_id,
        "EXECUTING"
    )

    # Step 4: External system commits the action
    external_response = execute_external_action(
        operation_id=operation_id,
        idempotency_key=f"REVOCATION_KEY_{operation_id}",
        action="TEST_EXTERNAL_ACTION",
        scenario="COMMIT"
    )

    assert external_response["external_response"] == "COMMITTED"

    # Step 5: Revoke permission while operation is in progress
    updated_permission, affected_operations = (
        revoke_permission_and_update_operations(
            permission_id,
            "Testing revocation during execution"
        )
    )

    print("\nPERMISSION AFTER REVOCATION:")
    print(updated_permission)

    assert updated_permission["status"] == "REVOKED"

    assert operation_id in affected_operations

    # Step 6: Check operation after revocation
    operation_after_revocation = get_operation(operation_id)

    print("\nOPERATION AFTER REVOCATION:")
    print(operation_after_revocation)

    assert operation_after_revocation["status"] == "REVOCATION_REQUESTED"

    assert operation_after_revocation["revocation_detected"] is True

    # Step 7: Reconcile external outcome
    result = reconcile_operation(operation_id)

    print("\nAFTER RECONCILIATION:")
    print(result)

    # Step 8: Verify final result
    assert result["external_outcome"] == "COMMITTED"

    assert result["status"] == "COMPLETED"

    assert result["reconciliation_status"] == "RECONCILED"

    # Step 9: Confirm permission remains revoked
    assert updated_permission["status"] == "REVOKED"

    print("\nREVOCATION RECONCILIATION TEST PASSED!")
