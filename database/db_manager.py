import sqlite3


DATABASE_NAME = "sentinel_x.db"


def get_connection():

    return sqlite3.connect(DATABASE_NAME)


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS incidents (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            severity TEXT,

            root_cause TEXT,

            cpu REAL,

            memory REAL,

            disk REAL,

            recovery_status TEXT,

            verification_status TEXT

        )
        """
    )

    connection.commit()

    connection.close()


def save_incident(incident):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO incidents (
            timestamp,
            severity,
            root_cause,
            cpu,
            memory,
            disk,
            recovery_status,
            verification_status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,

        (
            incident["timestamp"],
            incident["severity"],
            incident["root_cause"],
            incident["cpu"],
            incident["memory"],
            incident["disk"],
            incident["recovery_status"],
            incident["verification_status"]
        )
    )

    connection.commit()

    connection.close()


def get_incidents():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            timestamp,
            severity,
            root_cause,
            cpu,
            memory,
            disk,
            recovery_status,
            verification_status
        FROM incidents
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    connection.close()

    columns = [
        "ID",
        "Timestamp",
        "Severity",
        "Root Cause",
        "CPU",
        "Memory",
        "Disk",
        "Recovery",
        "Verification"
    ]

    return [
        dict(zip(columns, row))
        for row in rows
    ]