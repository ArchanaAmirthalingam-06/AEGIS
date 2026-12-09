
import json
from datetime import datetime, timezone
from uuid import uuid4

from database.database import get_connection


# ==========================================
# AUDIT SERVICE
# ==========================================

def initialize_audit_table():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (

                audit_id TEXT PRIMARY KEY,

                event_type TEXT NOT NULL,

                actor_type TEXT,

                actor_id TEXT,

                resource_type TEXT,

                resource_id TEXT,

                action TEXT NOT NULL,

                outcome TEXT NOT NULL,

                severity TEXT NOT NULL DEFAULT 'INFO',

                details_json TEXT,

                correlation_id TEXT,

                created_at TEXT NOT NULL

            )
        """)

        # Indexes for faster audit searches

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_audit_event_type
            ON audit_logs(event_type)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_audit_resource
            ON audit_logs(resource_type, resource_id)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_audit_created_at
            ON audit_logs(created_at)
        """)

        connection.commit()


# ==========================================
# RECORD AUDIT EVENT
# ==========================================

def record_audit_event(
    event_type: str,
    action: str,
    outcome: str,
    actor_type: str = None,
    actor_id: str = None,
    resource_type: str = None,
    resource_id: str = None,
    severity: str = "INFO",
    details: dict = None,
    correlation_id: str = None
):

    if not event_type or not event_type.strip():
        raise ValueError("event_type is required")

    if not action or not action.strip():
        raise ValueError("action is required")

    if not outcome or not outcome.strip():
        raise ValueError("outcome is required")

    allowed_severities = [
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL"
    ]

    if severity not in allowed_severities:
        raise ValueError("Invalid audit severity")

    audit_id = str(uuid4())

    current_time = datetime.now(
        timezone.utc
    ).isoformat()

    details_json = json.dumps(
        details or {},
        ensure_ascii=False,
        sort_keys=True
    )

    initialize_audit_table()

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO audit_logs (
                audit_id,
                event_type,
                actor_type,
                actor_id,
                resource_type,
                resource_id,
                action,
                outcome,
                severity,
                details_json,
                correlation_id,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            audit_id,
            event_type,
            actor_type,
            actor_id,
            resource_type,
            resource_id,
            action,
            outcome,
            severity,
            details_json,
            correlation_id,
            current_time
        ))

        connection.commit()

    return {
        "audit_id": audit_id,
        "event_type": event_type,
        "action": action,
        "outcome": outcome,
        "severity": severity,
        "created_at": current_time
    }


# ==========================================
# GET AUDIT EVENT BY ID
# ==========================================

def get_audit_event(audit_id: str):

    initialize_audit_table()

    with get_connection() as connection:

        row = connection.execute("""
            SELECT *
            FROM audit_logs
            WHERE audit_id = ?
        """, (audit_id,)).fetchone()

    if row is None:
        return None

    result = dict(row)

    result["details"] = json.loads(
        result.pop("details_json") or "{}"
    )

    return result


# ==========================================
# LIST AUDIT EVENTS WITH PAGINATION
# ==========================================

def get_audit_events(
    event_type: str = None,
    resource_id: str = None,
    limit: int = 50,
    offset: int = 0
):

    if limit < 1 or limit > 500:
        raise ValueError("limit must be between 1 and 500")

    if offset < 0:
        raise ValueError("offset cannot be negative")

    initialize_audit_table()

    query = """
        SELECT *
        FROM audit_logs
        WHERE 1 = 1
    """

    parameters = []

    if event_type:
        query += " AND event_type = ?"
        parameters.append(event_type)

    if resource_id:
        query += " AND resource_id = ?"
        parameters.append(resource_id)

    query += """
        ORDER BY created_at DESC, audit_id DESC
        LIMIT ? OFFSET ?
    """

    parameters.extend([limit, offset])

    with get_connection() as connection:

        rows = connection.execute(
            query,
            parameters
        ).fetchall()

    results = []

    for row in rows:

        item = dict(row)

        item["details"] = json.loads(
            item.pop("details_json") or "{}"
        )

        results.append(item)

    return results


# ==========================================
# GET TOTAL AUDIT EVENT COUNT
# ==========================================

def get_audit_events_count(
    event_type: str = None,
    resource_id: str = None
):

    initialize_audit_table()

    query = """
        SELECT COUNT(*)
        FROM audit_logs
        WHERE 1 = 1
    """

    parameters = []

    if event_type:
        query += " AND event_type = ?"
        parameters.append(event_type)

    if resource_id:
        query += " AND resource_id = ?"
        parameters.append(resource_id)

    with get_connection() as connection:

        count = connection.execute(
            query,
            parameters
        ).fetchone()[0]

    return count
