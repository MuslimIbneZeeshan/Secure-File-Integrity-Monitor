
import sqlite3
from datetime import datetime

from core.paths import DATABASE_PATH


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    """Create database tables if they do not exist."""

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS scan_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                scan_time TEXT NOT NULL,
                total_files INTEGER NOT NULL,
                safe_count INTEGER NOT NULL,
                modified_count INTEGER NOT NULL,
                missing_count INTEGER NOT NULL,
                new_count INTEGER NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS security_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_time TEXT NOT NULL,
                event_type TEXT NOT NULL,
                file_name TEXT NOT NULL,
                details TEXT
            )
        """)

    print("Database initialized successfully!")
    print(f"Database location: {DATABASE_PATH}")


def record_scan(results):
    """Save scan summary and security events."""

    initialize_database()

    counts = {
        "SAFE": 0,
        "MODIFIED": 0,
        "MISSING": 0,
        "NEW FILE": 0
    }

    scan_time = datetime.now().isoformat(timespec="seconds")

    with get_connection() as connection:

        cursor = connection.cursor()

        for result in results:

            event_type, _, file_name = result.partition(": ")

            if event_type in counts:
                counts[event_type] += 1

            if event_type in ("MODIFIED", "MISSING", "NEW FILE"):

                cursor.execute("""
                    INSERT INTO security_events
                    (event_time, event_type, file_name, details)
                    VALUES (?, ?, ?, ?)
                """, (
                    scan_time,
                    event_type,
                    file_name,
                    result
                ))

        cursor.execute("""
            INSERT INTO scan_history
            (
                scan_time,
                total_files,
                safe_count,
                modified_count,
                missing_count,
                new_count
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            scan_time,
            sum(counts.values()),
            counts["SAFE"],
            counts["MODIFIED"],
            counts["MISSING"],
            counts["NEW FILE"]
        ))

    print("Scan history saved successfully!")


def get_recent_scans(limit=10):

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM scan_history
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        return cursor.fetchall()


def get_recent_events(limit=20):

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM security_events
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        return cursor.fetchall()
