
import sqlite3
from pathlib import Path


# Database file location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "aegis.db"


# Create database connection
def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    # Enable foreign key validation
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# Create required database tables
def initialize_database():

    with get_connection() as connection:

        # Permissions table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS permissions (

                permission_id TEXT PRIMARY KEY,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                revoked_at TEXT,
                reason TEXT

            )
        """)

        # Operations table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS operations (

                operation_id TEXT PRIMARY KEY,
                agent_id TEXT NOT NULL,
                permission_id TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                revocation_detected INTEGER NOT NULL DEFAULT 0,
                external_outcome TEXT NOT NULL,

                FOREIGN KEY (permission_id)
                REFERENCES permissions(permission_id)

            )
        """)

        # Indexes for faster searching
        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_operations_permission
            ON operations(permission_id)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_operations_status
            ON operations(status)
        """)

        connection.commit()
