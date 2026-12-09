
from uuid import uuid4

import pytest

from permission_registry import (
    register_permission,
    revoke_permission_and_update_operations
)

from operation_registry import (
    create_operation,
    update_operation_status
)

from execution_gateway import (
    execute_authorized_external_action
)

from external_simulator.simulator import (
    get_transaction_by_operation
)


def test_stale_permission_is_blocked():

    # Step 1: Create unique permission
    permission_id = f"STALE_TEST_{uuid4()}"

    permission = register_permission(permission_id)

    assert permission["status"] == "ACTIVE"

    # Step 2: Create operation
    operation = create_operation(
        agent_id="AGENT_STALE_TEST",
        permission_id=permission_id
    )

    operation_id = operation["operation_id"]

    # Step 3: Start operation
    update_operation_status(
        operation_id,
        "EXECUTING"
    )

    # Step 4: Simulate worker caching old permission
    cached_permission_status = "ACTIVE"

    assert cached_permission_status == "ACTIVE"

    # Step 5: User revokes permission
    updated_permission, affected_operations = (
        revoke_permission_and_update_operations(
            permission_id,
            "Testing stale permission protection"
        )
    )

    assert updated_permission["status"] == "REVOKED"

    assert operation_id in affected_operations

    # Step 6: Delayed worker attempts execution
    with pytest.raises(PermissionError):

        execute_authorized_external_action(
            operation_id=operation_id,
            idempotency_key=f"STALE_KEY_{uuid4()}",
            action="SEND_PAYMENT",
            scenario="COMMIT"
        )

    # Step 7: Verify no external transaction was created
    transaction = get_transaction_by_operation(
        operation_id
    )

    assert transaction is None

    print("\nSTALE PERMISSION TEST PASSED")
    print("Cached permission:", cached_permission_status)
    print("Current permission:", updated_permission["status"])
    print("External execution: BLOCKED")
    print("External transaction:", transaction)
