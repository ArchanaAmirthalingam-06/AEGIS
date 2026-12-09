
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4

from database.database import initialize_database
from permission_registry import (
    register_permission,
    get_permission,
    revoke_permission_and_update_operations
)

from operation_registry import (
    create_operation,
    get_all_operations
)


# ==========================================
# CREATE OPERATION THREAD
# ==========================================

def create_worker(barrier, permission_id):

    barrier.wait()

    try:

        operation = create_operation(
            "AGENT_TEST",
            permission_id
        )

        return {
            "result": "CREATED",
            "operation_id": operation["operation_id"]
        }

    except ValueError as error:

        return {
            "result": "BLOCKED",
            "message": str(error)
        }


# ==========================================
# REVOKE PERMISSION THREAD
# ==========================================

def revoke_worker(barrier, permission_id):

    barrier.wait()

    permission, affected_operations = (
        revoke_permission_and_update_operations(
            permission_id,
            "Concurrent request safety test"
        )
    )

    return {
        "permission": permission,
        "affected_operations": affected_operations
    }


# ==========================================
# RUN CONCURRENCY TEST
# ==========================================

def test_concurrency():

    initialize_database()

    total_tests = 10

    print("\nAEGIS CONCURRENCY TEST STARTED\n")

    for test_number in range(1, total_tests + 1):

        permission_id = (
            f"PERM_CONCURRENT_{uuid4().hex[:8]}"
        )

        # Create a fresh ACTIVE permission
        register_permission(permission_id)

        # Both threads wait until they are ready
        barrier = Barrier(2)

        with ThreadPoolExecutor(max_workers=2) as executor:

            create_future = executor.submit(
                create_worker,
                barrier,
                permission_id
            )

            revoke_future = executor.submit(
                revoke_worker,
                barrier,
                permission_id
            )

            create_result = create_future.result()

            revoke_result = revoke_future.result()

        # Check final permission state
        permission = get_permission(permission_id)

        assert permission is not None
        assert permission["status"] == "REVOKED"

        # Find all operations for this permission
        operations = [
            operation
            for operation in get_all_operations()
            if operation["permission_id"] == permission_id
        ]

        if create_result["result"] == "CREATED":

            # Creation happened before revocation
            assert len(operations) == 1

            operation = operations[0]

            assert operation["status"] == "REVOCATION_REQUESTED"
            assert operation["revocation_detected"] is True

            assert (
                operation["operation_id"]
                in revoke_result["affected_operations"]
            )

            print(
                f"Test {test_number}: "
                "CREATED -> REVOCATION_REQUESTED"
            )

        else:

            # Revocation happened before creation
            assert create_result["result"] == "BLOCKED"
            assert len(operations) == 0
            assert revoke_result["affected_operations"] == []

            print(
                f"Test {test_number}: "
                "CREATE BLOCKED -> PERMISSION REVOKED"
            )

    print("\nALL CONCURRENCY CHECKS PASSED!")
    print("Final permission states: REVOKED")
    print("No unsafe operation state detected.")


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    test_concurrency()
