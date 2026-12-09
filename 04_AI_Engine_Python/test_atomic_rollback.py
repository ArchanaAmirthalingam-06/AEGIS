
from database.database import (
    initialize_database,
    get_connection
)

from permission_registry import register_permission


def test_atomic_rollback():

    initialize_database()

    permission_id = "PERM_ROLLBACK_TEST"
    operation_id = "OP_ROLLBACK_TEST"

    # Clean up old test records, if any
    with get_connection() as connection:

        connection.execute(
            "DELETE FROM operations WHERE operation_id = ?",
            (operation_id,)
        )

        connection.execute(
            "DELETE FROM permissions WHERE permission_id = ?",
            (permission_id,)
        )

    # Create a fresh ACTIVE permission
    register_permission(permission_id)

    # Create a test operation
    with get_connection() as connection:

        connection.execute(
            """
            INSERT INTO operations (
                operation_id,
                agent_id,
                permission_id,
                status,
                created_at,
                updated_at,
                revocation_detected,
                external_outcome
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                operation_id,
                "AGENT_TEST",
                permission_id,
                "CREATED",
                "2026-12-06T00:00:00+00:00",
                "2026-12-06T00:00:00+00:00",
                0,
                "NOT_STARTED"
            )
        )

    # Simulate a failure during revocation
    try:

        with get_connection() as connection:

            connection.execute("BEGIN IMMEDIATE")

            # First change: revoke permission
            connection.execute(
                """
                UPDATE permissions
                SET status = 'REVOKED'
                WHERE permission_id = ?
                """,
                (permission_id,)
            )

            # Simulate an unexpected failure
            raise RuntimeError(
                "SIMULATED_FAILURE"
            )

    except RuntimeError as error:

        print("Expected test error:", error)

    # Verify database state after rollback
    with get_connection() as connection:

        permission = connection.execute(
            """
            SELECT status
            FROM permissions
            WHERE permission_id = ?
            """,
            (permission_id,)
        ).fetchone()

        operation = connection.execute(
            """
            SELECT status, revocation_detected
            FROM operations
            WHERE operation_id = ?
            """,
            (operation_id,)
        ).fetchone()

    print("\nROLLBACK TEST RESULTS")

    print("Permission status:", permission["status"])
    print("Operation status:", operation["status"])
    print(
        "Revocation detected:",
        bool(operation["revocation_detected"])
    )

    assert permission["status"] == "ACTIVE"
    assert operation["status"] == "CREATED"
    assert operation["revocation_detected"] == 0

    print("\nSUCCESS: Transaction rollback verified!")


if __name__ == "__main__":

    test_atomic_rollback()
