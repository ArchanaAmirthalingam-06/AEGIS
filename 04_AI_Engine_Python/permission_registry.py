
from datetime import datetime, timezone

from database.database import get_connection


# ==========================================
# REGISTER A NEW PERMISSION
# ==========================================

def register_permission(permission_id: str):

    permission = {
        "permission_id": permission_id,
        "status": "ACTIVE",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "revoked_at": None,
        "reason": None
    }

    with get_connection() as connection:

        connection.execute(
            """
            INSERT INTO permissions (
                permission_id,
                status,
                created_at,
                revoked_at,
                reason
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                permission["permission_id"],
                permission["status"],
                permission["created_at"],
                permission["revoked_at"],
                permission["reason"]
            )
        )

    return permission


# ==========================================
# CONVERT DATABASE ROW
# ==========================================

def convert_permission(row):

    if row is None:
        return None

    return dict(row)


# ==========================================
# GET ONE PERMISSION
# ==========================================

def get_permission(permission_id: str):

    with get_connection() as connection:

        row = connection.execute(
            """
            SELECT *
            FROM permissions
            WHERE permission_id = ?
            """,
            (permission_id,)
        ).fetchone()

    return convert_permission(row)


# ==========================================
# GET ALL PERMISSIONS
# ==========================================

def get_all_permissions():

    with get_connection() as connection:

        rows = connection.execute(
            """
            SELECT *
            FROM permissions
            """
        ).fetchall()

    return [
        dict(row)
        for row in rows
    ]


# ==========================================
# ATOMIC PERMISSION REVOCATION
# ==========================================

def revoke_permission_and_update_operations(
    permission_id: str,
    reason: str
):

    current_time = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:

        # Acquire SQLite write lock before reading
        connection.execute("BEGIN IMMEDIATE")

        # Check permission inside the transaction
        permission = connection.execute(
            """
            SELECT *
            FROM permissions
            WHERE permission_id = ?
            """,
            (permission_id,)
        ).fetchone()

        if permission is None:

            return None, []

        # Prevent repeated revocation updates
        if permission["status"] == "REVOKED":

            return dict(permission), []

        # Find operations that can receive revocation
        affected_rows = connection.execute(
            """
            SELECT operation_id
            FROM operations
            WHERE permission_id = ?
              AND status IN ('CREATED', 'EXECUTING')
            """,
            (permission_id,)
        ).fetchall()

        affected_operations = [
            row["operation_id"]
            for row in affected_rows
        ]

        # Revoke permission
        connection.execute(
            """
            UPDATE permissions
            SET status = ?,
                revoked_at = ?,
                reason = ?
            WHERE permission_id = ?
              AND status = 'ACTIVE'
            """,
            (
                "REVOKED",
                current_time,
                reason,
                permission_id
            )
        )

        # Update all eligible operations
        connection.execute(
            """
            UPDATE operations
            SET status = ?,
                revocation_detected = 1,
                updated_at = ?
            WHERE permission_id = ?
              AND status IN ('CREATED', 'EXECUTING')
            """,
            (
                "REVOCATION_REQUESTED",
                current_time,
                permission_id
            )
        )

        # Read updated permission
        updated_permission = connection.execute(
            """
            SELECT *
            FROM permissions
            WHERE permission_id = ?
            """,
            (permission_id,)
        ).fetchone()

    return dict(updated_permission), affected_operations


# ==========================================
# CHECK ACTIVE PERMISSION
# ==========================================

def is_permission_active(permission_id: str):

    permission = get_permission(permission_id)

    if permission is None:
        return False

    return permission["status"] == "ACTIVE"
