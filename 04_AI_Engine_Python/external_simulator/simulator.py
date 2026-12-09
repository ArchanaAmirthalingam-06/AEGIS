
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4


# ==========================================
# EXTERNAL SIMULATOR DATABASE
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "external.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    return connection


# ==========================================
# INITIALIZE EXTERNAL DATABASE
# ==========================================

def initialize_simulator():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS external_transactions (

                transaction_id TEXT PRIMARY KEY,

                idempotency_key TEXT UNIQUE NOT NULL,

                operation_id TEXT NOT NULL,

                action TEXT NOT NULL,

                status TEXT NOT NULL,

                created_at TEXT NOT NULL,

                updated_at TEXT NOT NULL

            )
        """)

        connection.commit()


# ==========================================
# EXECUTE EXTERNAL ACTION
# ==========================================

def execute_external_action(
    operation_id: str,
    idempotency_key: str,
    action: str,
    scenario: str
):

    allowed_scenarios = [
        "COMMIT",
        "FAIL",
        "TIMEOUT",
        "RESPONSE_LOST"
    ]

    if scenario not in allowed_scenarios:

        raise ValueError("Invalid simulation scenario")

    current_time = datetime.now(
        timezone.utc
    ).isoformat()

    initialize_simulator()

    with get_connection() as connection:

        # Check duplicate request
        existing = connection.execute(
            """
            SELECT *
            FROM external_transactions
            WHERE idempotency_key = ?
            """,
            (idempotency_key,)
        ).fetchone()

        if existing is not None:

            return {
                "message": "Duplicate request detected",
                "duplicate": True,
                "transaction": dict(existing)
            }

        # Simulate timeout before transaction creation
        if scenario == "TIMEOUT":

            return {
                "message": "External service timeout",
                "duplicate": False,
                "external_response": "TIMEOUT",
                "transaction_id": None
            }

        transaction_id = str(uuid4())

        if scenario == "COMMIT":

            status = "COMMITTED"

        elif scenario == "FAIL":

            status = "FAILED"

        else:

            # RESPONSE_LOST means action committed,
            # but caller does not receive the result.
            status = "COMMITTED"

        # Store transaction
        connection.execute(
            """
            INSERT INTO external_transactions (
                transaction_id,
                idempotency_key,
                operation_id,
                action,
                status,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                transaction_id,
                idempotency_key,
                operation_id,
                action,
                status,
                current_time,
                current_time
            )
        )

        connection.commit()

        if scenario == "RESPONSE_LOST":

            return {
                "message": (
                    "External action committed "
                    "but response lost"
                ),
                "duplicate": False,
                "external_response": "UNKNOWN",
                "transaction_id": transaction_id
            }

        return {
            "message": "External action processed",
            "duplicate": False,
            "external_response": status,
            "transaction_id": transaction_id
        }


# ==========================================
# LOOK UP TRANSACTION BY IDEMPOTENCY KEY
# ==========================================

def get_external_transaction(idempotency_key: str):

    initialize_simulator()

    with get_connection() as connection:

        transaction = connection.execute(
            """
            SELECT *
            FROM external_transactions
            WHERE idempotency_key = ?
            """,
            (idempotency_key,)
        ).fetchone()

    if transaction is None:

        return None

    return dict(transaction)


# ==========================================
# LOOK UP TRANSACTION BY OPERATION ID
# ==========================================

def get_transaction_by_operation(operation_id: str):

    initialize_simulator()

    with get_connection() as connection:

        transaction = connection.execute(
            """
            SELECT *
            FROM external_transactions
            WHERE operation_id = ?
            ORDER BY created_at DESC
            LIMIT 1
            """,
            (operation_id,)
        ).fetchone()

    if transaction is None:

        return None

    return dict(transaction)
