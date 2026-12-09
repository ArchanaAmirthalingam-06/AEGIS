
from datetime import datetime, timezone
from uuid import uuid4

from database.database import get_connection


# ==========================================
# ALLOWED OPERATION STATUS TRANSITIONS
# ==========================================

ALLOWED_TRANSITIONS = {
    "CREATED": [
        "EXECUTING",
        "BLOCKED",
        "FAILED",
        "REVOCATION_REQUESTED"
    ],

    "EXECUTING": [
        "REVOCATION_REQUESTED",
        "COMPLETED",
        "FAILED",
        "UNKNOWN"
    ],

    "REVOCATION_REQUESTED": [
        "BLOCKED",
        "COMPLETED",
        "FAILED",
        "UNKNOWN"
    ],

    "UNKNOWN": [
        "COMPLETED",
        "FAILED"
    ],

    "BLOCKED": [],
    "COMPLETED": [],
    "FAILED": []
}


# ==========================================
# CONVERT DATABASE ROW INTO DICTIONARY
# ==========================================

def convert_operation(row):

    if row is None:
        return None

    operation = dict(row)

    operation["revocation_detected"] = bool(
        operation["revocation_detected"]
    )

    return operation


# ==========================================
# CREATE OPERATION WITH FAIL-CLOSED SECURITY
# ==========================================

def create_operation(agent_id: str, permission_id: str):

    operation_id = str(uuid4())

    current_time = datetime.now(timezone.utc).isoformat()

    operation = {
        "operation_id": operation_id,
        "agent_id": agent_id,
        "permission_id": permission_id,
        "status": "CREATED",
        "created_at": current_time,
        "updated_at": current_time,
        "revocation_detected": False,
        "external_outcome": "NOT_STARTED"
    }

    with get_connection() as connection:

        # Start an immediate database transaction
        connection.execute("BEGIN IMMEDIATE")

        # Check permission inside the transaction
        permission = connection.execute(
            """
            SELECT status
            FROM permissions
            WHERE permission_id = ?
            """,
            (permission_id,)
        ).fetchone()

        # Fail-closed authorization
        if (
            permission is None
            or permission["status"] != "ACTIVE"
        ):

            raise ValueError(
                "Permission is missing or revoked. Operation blocked."
            )

        # Insert operation only if permission is ACTIVE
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
                operation["operation_id"],
                operation["agent_id"],
                operation["permission_id"],
                operation["status"],
                operation["created_at"],
                operation["updated_at"],
                0,
                operation["external_outcome"]
            )
        )

    return operation


# ==========================================
# GET SINGLE OPERATION
# ==========================================

def get_operation(operation_id: str):

    with get_connection() as connection:

        row = connection.execute(
            """
            SELECT *
            FROM operations
            WHERE operation_id = ?
            """,
            (operation_id,)
        ).fetchone()

    return convert_operation(row)


# ==========================================
# GET ALL OPERATIONS
# ==========================================

def get_all_operations():

    with get_connection() as connection:

        rows = connection.execute(
            """
            SELECT *
            FROM operations
            """
        ).fetchall()

    return [
        convert_operation(row)
        for row in rows
    ]


# ==========================================
# UPDATE OPERATION STATUS
# ==========================================

def update_operation_status(operation_id: str, new_status: str):

    operation = get_operation(operation_id)

    if operation is None:
        return None

    if new_status not in ALLOWED_TRANSITIONS:
        raise ValueError("Invalid operation status")

    current_status = operation["status"]

    # Validate external outcome before final status transition
    if current_status == "UNKNOWN":

        if new_status == "COMPLETED":

            if operation["external_outcome"] != "COMMITTED":

                raise ValueError(
                    "Cannot mark COMPLETED unless external outcome is COMMITTED"
                )

        if new_status == "FAILED":

            if operation["external_outcome"] != "FAILED":

                raise ValueError(
                    "Cannot mark FAILED unless external outcome is FAILED"
                )

    # Allow repeated same-status requests safely
    if current_status == new_status:
        return operation

    allowed_next = ALLOWED_TRANSITIONS[current_status]

    if new_status not in allowed_next:

        raise ValueError(
            f"Invalid transition: {current_status} -> {new_status}"
        )

    updated_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:

        connection.execute(
            """
            UPDATE operations
            SET status = ?,
                updated_at = ?
            WHERE operation_id = ?
              AND status = ?
            """,
            (
                new_status,
                updated_at,
                operation_id,
                current_status
            )
        )

        connection.commit()

    return get_operation(operation_id)


# ==========================================
# MARK REVOCATION DETECTED
# ==========================================

def mark_revocation_detected(operation_id: str):

    operation = get_operation(operation_id)

    if operation is None:
        return None

    updated_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:

        connection.execute(
            """
            UPDATE operations
            SET revocation_detected = ?,
                updated_at = ?
            WHERE operation_id = ?
            """,
            (
                1,
                updated_at,
                operation_id
            )
        )

        connection.commit()

    return get_operation(operation_id)


# ==========================================
# UPDATE EXTERNAL OUTCOME
# ==========================================

def update_external_outcome(operation_id: str, outcome: str):

    operation = get_operation(operation_id)

    if operation is None:
        return None

    allowed_outcomes = [
        "NOT_STARTED",
        "COMMITTED",
        "FAILED",
        "UNKNOWN"
    ]

    if outcome not in allowed_outcomes:

        raise ValueError("Invalid external outcome")

    updated_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:

        connection.execute(
            """
            UPDATE operations
            SET external_outcome = ?,
                updated_at = ?
            WHERE operation_id = ?
            """,
            (
                outcome,
                updated_at,
                operation_id
            )
        )

        connection.commit()

    return get_operation(operation_id)
